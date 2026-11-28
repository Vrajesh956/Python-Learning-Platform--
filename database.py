"""
SQLite Database Layer for PyMaster AI application.
Manages users, authentication sessions, course progress, quiz results, chat history, and gamification state.
"""

import os
import sqlite3
import json
from datetime import datetime
from utils.helpers import hash_password, verify_password

DB_DIR = os.path.join(os.path.dirname(__file__), "database")
DB_PATH = os.path.join(DB_DIR, "pymaster.db")

class Database:
    def __init__(self):
        os.makedirs(DB_DIR, exist_ok=True)
        self.init_db()

    def get_connection(self):
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn

    def init_db(self):
        """Initializes database schema."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Users Table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                dob TEXT,
                learning_level TEXT DEFAULT 'Beginner',
                profile_pic TEXT DEFAULT 'default',
                xp INTEGER DEFAULT 100,
                coins INTEGER DEFAULT 50,
                daily_streak INTEGER DEFAULT 1,
                last_active_date TEXT,
                created_at TEXT
            )
            """)

            # Sessions Table (Remember Me)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER UNIQUE NOT NULL,
                remember_token TEXT NOT NULL,
                last_login TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
            """)

            # Chapter Progress Table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS chapter_progress (
                user_id INTEGER NOT NULL,
                chapter_id INTEGER NOT NULL,
                status TEXT DEFAULT 'locked',
                video_pos REAL DEFAULT 0.0,
                mcq_score INTEGER DEFAULT 0,
                completed_at TEXT,
                PRIMARY KEY (user_id, chapter_id),
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
            """)

            # Chat History Table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                sender TEXT NOT NULL,
                message TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
            """)

            # Coding Practice Attempts
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS coding_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                problem_id TEXT NOT NULL,
                user_code TEXT NOT NULL,
                status TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
            """)

            # Bookmarks (used by toggle_bookmark / get_user_bookmarks)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS bookmarks (
                user_id INTEGER NOT NULL,
                item_type TEXT NOT NULL,
                item_id TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (user_id, item_type, item_id),
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
            """)

            # App Settings Table (e.g. Gemini API Key)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS app_settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
            """)

            # Reward Purchases Table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS reward_purchases (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                item_id TEXT NOT NULL,
                price_paid INTEGER NOT NULL,
                purchased_at TEXT NOT NULL,
                UNIQUE(user_id, item_id),
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
            """)

            conn.commit()
            
        # Create default demo user if db is fresh
        self._ensure_demo_user()

    def get_setting(self, key: str, default: str = "") -> str:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT value FROM app_settings WHERE key = ?", (key,))
            row = cursor.fetchone()
            return row["value"] if row else default

    def set_setting(self, key: str, value: str):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            INSERT INTO app_settings (key, value) VALUES (?, ?)
            ON CONFLICT(key) DO UPDATE SET value = ?
            """, (key, value, value))
            conn.commit()


    def _ensure_demo_user(self):
        """Creates a default demo user account if no users exist and sets active session."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) as cnt FROM users")
            if cursor.fetchone()["cnt"] == 0:
                success, msg, user = self.register_user(
                    name="Alex Mercer",
                    username="alex",
                    email="alex@pymaster.ai",
                    password="password123",
                    dob="2000-01-01",
                    learning_level="Beginner"
                )
                if success and user:
                    self.login_user("alex", "password123", remember_me=True)


    def register_user(self, name, username, email, password, dob="", learning_level="Beginner") -> tuple[bool, str, dict]:
        """Registers a new user into SQLite."""
        hashed = hash_password(password)
        now = datetime.now().isoformat()
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                INSERT INTO users (name, username, email, password_hash, dob, learning_level, created_at, last_active_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (name, username, email, hashed, dob, learning_level, now, now))
                user_id = cursor.lastrowid
                
                # Unlock Chapter 1 by default
                cursor.execute("""
                INSERT INTO chapter_progress (user_id, chapter_id, status)
                VALUES (?, 1, 'unlocked')
                """, (user_id,))
                
                conn.commit()
                user = self.get_user_by_id(user_id)
                return (True, "Account created successfully!", user)
        except sqlite3.IntegrityError as e:
            if "username" in str(e):
                return (False, "Username is already taken.", None)
            if "email" in str(e):
                return (False, "Email address is already registered.", None)
            return (False, "Registration failed due to a database error.", None)

    def login_user(self, username_or_email, password, remember_me=False) -> tuple[bool, str, dict]:
        """Authenticates user and handles remember session."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            SELECT * FROM users WHERE username = ? OR email = ?
            """, (username_or_email, username_or_email))
            row = cursor.fetchone()
            
            if not row:
                return (False, "Invalid username/email or password.", None)
                
            user_dict = dict(row)
            if not verify_password(password, user_dict["password_hash"]):
                return (False, "Invalid username/email or password.", None)
                
            # Update streak and last active date (commit so the fresh read below sees it)
            self._update_user_streak(conn, user_dict["id"])
            conn.commit()

            if remember_me:
                token = hash_password(f"{user_dict['id']}_{user_dict['username']}_{datetime.now()}")
                cursor.execute("""
                INSERT OR REPLACE INTO sessions (user_id, remember_token, last_login)
                VALUES (?, ?, ?)
                """, (user_dict["id"], token, datetime.now().isoformat()))
                conn.commit()

            updated_user = self.get_user_by_id(user_dict["id"])
            return (True, "Login successful!", updated_user)

    def _update_user_streak(self, conn, user_id):
        """Calculates and updates daily streak."""
        cursor = conn.cursor()
        cursor.execute("SELECT last_active_date, daily_streak FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        if not row:
            return
            
        last_active = row["last_active_date"]
        streak = row["daily_streak"]
        today = datetime.now().date()
        
        if last_active:
            last_date = datetime.fromisoformat(last_active).date()
            diff_days = (today - last_date).days
            if diff_days == 1:
                streak += 1
            elif diff_days > 1:
                streak = 1
        else:
            streak = 1
            
        cursor.execute("""
        UPDATE users SET daily_streak = ?, last_active_date = ? WHERE id = ?
        """, (streak, datetime.now().isoformat(), user_id))

    def get_remembered_session(self) -> dict:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            SELECT u.* FROM users u 
            JOIN sessions s ON u.id = s.user_id 
            ORDER BY s.last_login DESC LIMIT 1
            """)
            row = cursor.fetchone()
            return dict(row) if row else None

    def clear_remembered_session(self, user_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM sessions WHERE user_id = ?", (user_id,))
            conn.commit()

    def get_user_by_id(self, user_id) -> dict:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def add_user_rewards(self, user_id, xp_gain: int, coins_gain: int):
        """Adds XP and Coins to user account."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            UPDATE users SET xp = xp + ?, coins = coins + ? WHERE id = ?
            """, (xp_gain, coins_gain, user_id))
            conn.commit()

    def update_user_profile(self, user_id, name, email, learning_level):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            UPDATE users SET name = ?, email = ?, learning_level = ? WHERE id = ?
            """, (name, email, learning_level, user_id))
            conn.commit()

    def update_password(self, user_id, new_password):
        hashed = hash_password(new_password)
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE users SET password_hash = ? WHERE id = ?", (hashed, user_id))
            conn.commit()

    # --- Chapter Progress ---
    def get_chapter_progress(self, user_id, chapter_id) -> dict:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM chapter_progress WHERE user_id = ? AND chapter_id = ?", (user_id, chapter_id))
            row = cursor.fetchone()
            if row:
                return dict(row)
            # Default state
            status = 'unlocked' if chapter_id == 1 else 'locked'
            return {'user_id': user_id, 'chapter_id': chapter_id, 'status': status, 'video_pos': 0.0, 'mcq_score': 0}

    def get_all_chapters_progress(self, user_id) -> dict:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM chapter_progress WHERE user_id = ?", (user_id,))
            rows = cursor.fetchall()
            res = {}
            for r in rows:
                d = dict(r)
                res[d['chapter_id']] = d
            return res

    def save_video_position(self, user_id, chapter_id, position_sec):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            INSERT INTO chapter_progress (user_id, chapter_id, video_pos, status)
            VALUES (?, ?, ?, 'unlocked')
            ON CONFLICT(user_id, chapter_id) DO UPDATE SET video_pos = ?
            """, (user_id, chapter_id, position_sec, position_sec))
            conn.commit()

    def complete_chapter(self, user_id, chapter_id, mcq_score=100):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            now = datetime.now().isoformat()
            cursor.execute("""
            INSERT INTO chapter_progress (user_id, chapter_id, status, mcq_score, completed_at)
            VALUES (?, ?, 'completed', ?, ?)
            ON CONFLICT(user_id, chapter_id) DO UPDATE SET status = 'completed', mcq_score = ?, completed_at = ?
            """, (user_id, chapter_id, mcq_score, now, mcq_score, now))
            
            # Unlock next chapter
            next_chap = chapter_id + 1
            if next_chap <= 16:
                cursor.execute("""
                INSERT INTO chapter_progress (user_id, chapter_id, status)
                VALUES (?, ?, 'unlocked')
                ON CONFLICT(user_id, chapter_id) DO UPDATE SET status = CASE WHEN status = 'locked' THEN 'unlocked' ELSE status END
                """, (user_id, next_chap))

            # Reward user with 150 XP & 30 Coins
            cursor.execute("UPDATE users SET xp = xp + 150, coins = coins + 30 WHERE id = ?", (user_id,))
            conn.commit()

    # --- Chat History ---
    def get_chat_history(self, user_id) -> list[dict]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM chat_history WHERE user_id = ? ORDER BY id ASC", (user_id,))
            return [dict(r) for r in cursor.fetchall()]

    def add_chat_message(self, user_id, sender, message):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            now = datetime.now().isoformat()
            cursor.execute("""
            INSERT INTO chat_history (user_id, sender, message, timestamp)
            VALUES (?, ?, ?, ?)
            """, (user_id, sender, message, now))
            conn.commit()

    def clear_chat_history(self, user_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM chat_history WHERE user_id = ?", (user_id,))
            conn.commit()

    # --- Coding Attempts & Bookmarks ---
    def save_coding_attempt(self, user_id, problem_id, user_code, status):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            now = datetime.now().isoformat()
            cursor.execute("""
            INSERT INTO coding_attempts (user_id, problem_id, user_code, status, timestamp)
            VALUES (?, ?, ?, ?, ?)
            """, (user_id, problem_id, user_code, status, now))
            
            if status == "passed":
                cursor.execute("UPDATE users SET xp = xp + 50, coins = coins + 15 WHERE id = ?", (user_id,))
            conn.commit()

    def toggle_bookmark(self, user_id, item_type, item_id) -> bool:
        """Toggles bookmark state. Returns True if bookmarked, False if removed."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT 1 FROM bookmarks WHERE user_id = ? AND item_type = ? AND item_id = ?", (user_id, item_type, item_id))
            exists = cursor.fetchone()
            if exists:
                cursor.execute("DELETE FROM bookmarks WHERE user_id = ? AND item_type = ? AND item_id = ?", (user_id, item_type, item_id))
                conn.commit()
                return False
            else:
                cursor.execute("INSERT INTO bookmarks (user_id, item_type, item_id) VALUES (?, ?, ?)", (user_id, item_type, item_id))
                conn.commit()
                return True

    def get_user_bookmarks(self, user_id, item_type) -> list[str]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT item_id FROM bookmarks WHERE user_id = ? AND item_type = ?", (user_id, item_type))
            return [r["item_id"] for r in cursor.fetchall()]

    # --- Leaderboard ---
    def get_leaderboard(self, limit=10) -> list[dict]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            SELECT name, username, xp, coins, learning_level FROM users 
            ORDER BY xp DESC LIMIT ?
            """, (limit,))
            return [dict(r) for r in cursor.fetchall()]

    # --- Reward Shop ---
    def purchase_reward(self, user_id, item_id, price) -> bool:
        """Atomically deducts coins and records a reward purchase. Returns True on success."""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                # Check the user has enough coins
                cursor.execute("SELECT coins FROM users WHERE id = ?", (user_id,))
                row = cursor.fetchone()
                if not row or row["coins"] < price:
                    return False
                # Deduct coins
                cursor.execute("UPDATE users SET coins = coins - ? WHERE id = ?", (price, user_id))
                # Record purchase
                now = datetime.now().isoformat()
                cursor.execute("""
                INSERT INTO reward_purchases (user_id, item_id, price_paid, purchased_at)
                VALUES (?, ?, ?, ?)
                """, (user_id, item_id, price, now))
                conn.commit()
                return True
        except Exception:
            return False

    def get_owned_rewards(self, user_id) -> list[str]:
        """Returns a list of item_id strings the user has purchased."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT item_id FROM reward_purchases WHERE user_id = ?", (user_id,))
            return [r["item_id"] for r in cursor.fetchall()]
