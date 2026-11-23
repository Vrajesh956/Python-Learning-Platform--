"""
Helper utilities for security, formatting, quotes, and achievement logic.
"""

import hashlib
import random
from datetime import datetime

MOTIVATIONAL_QUOTES = [
    "“First, solve the problem. Then, write the code.” – John Johnson",
    "“Experience is the name everyone gives to their mistakes.” – Oscar Wilde",
    "“Knowledge is power. Focus is the key to unlocking it.” – Francis Bacon",
    "“Code is like humor. When you have to explain it, it’s bad.” – Cory House",
    "“Fix the cause, not the symptom.” – Steve Maguire",
    "“Simplicity is prerequisite for reliability.” – Edsger W. Dijkstra",
    "“Make it work, make it right, make it fast.” – Kent Beck",
    "“Python is an experiment in how much freedom programmers need.” – Guido van Rossum",
    "“The only way to learn a new programming language is by writing programs in it.” – Dennis Ritchie",
    "“Don't comment bad code—rewrite it.” – Brian Kernighan",
    "“Focus is a muscle. The more you practice deep study, the easier it becomes.” – Cal Newport",
    "“Success in coding is 1% inspiration and 99% debugging.” – Thomas Edison",
    "“Stay hungry, stay foolish. Keep building every day.” – Steve Jobs",
    "“Computers are fast; programmers keep them fast with clean code.” – Linus Torvalds",
    "“Small daily improvements over time lead to stunning results.” – Robin Sharma",
    "“The most damaging phrase in the language is 'We've always done it this way.'” – Grace Hopper",
    "“Programming isn't about what you know; it's about what you can figure out.” – Chris Pine",
    "“Any fool can write code that a computer can understand. Good programmers write code that humans can understand.” – Martin Fowler",
    "“Confusion is the first step toward clarity. Keep pushing forward!” – PyMaster AI",
    "“Consistency beats intensity. 30 minutes of Python daily creates a Master Developer.” – PyMaster AI",
    "“Great developers aren't born; they are forged through thousands of debugged lines.” – Anonymous",
    "“Do one thing every day that challenges your brain.” – Eleanor Roosevelt",
    "“You don't have to be great to start, but you have to start to be great.” – Zig Ziglar",
    "“Code with purpose. Learn with passion. Build without limits.” – PyMaster AI",
    "“Your future self will thank you for the focus you invest today.” – Anonymous"
]

def hash_password(password: str) -> str:
    """Hashes a password string using SHA-256."""
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def verify_password(password: str, hashed_password: str) -> bool:
    """Verifies a password string against a SHA-256 hash."""
    return hash_password(password) == hashed_password

def get_daily_quote() -> str:
    """Returns a motivational programming quote based on the current day."""
    day_of_year = datetime.now().timetuple().tm_yday
    return MOTIVATIONAL_QUOTES[day_of_year % len(MOTIVATIONAL_QUOTES)]

def get_random_quote() -> str:
    """Returns a random motivational focus quote from the collection."""
    return random.choice(MOTIVATIONAL_QUOTES)


def format_date(date_str: str) -> str:
    """Formats ISO date string to a human readable date."""
    if not date_str:
        return "N/A"
    try:
        dt = datetime.fromisoformat(date_str)
        return dt.strftime("%b %d, %Y")
    except Exception:
        return date_str

def calculate_level_xp(xp: int) -> tuple[int, int, int]:
    """
    Calculates current level, XP within current level, and target XP for next level.
    Each level requires 500 XP.
    Returns: (level, current_level_xp, max_level_xp)
    """
    level = (xp // 500) + 1
    current_xp = xp % 500
    return (level, current_xp, 500)

def evaluate_badges(xp: int, completed_chapters_count: int, quiz_count: int, streak: int) -> list[dict]:
    """
    Evaluates earned badges based on user stats.
    Returns list of badges with unlock status, tier (Bronze, Silver, Gold, Diamond), and star rating.
    """
    badges = [
        {
            "id": "starter",
            "title": "Python Novice",
            "desc": "Create account and start learning",
            "tier": "Bronze",
            "stars": 1,
            "unlocked": True,
            "color": "#CD7F32"
        },
        {
            "id": "streak_3",
            "title": "Consistent Learner",
            "desc": "Maintain a 3-day study streak",
            "tier": "Bronze",
            "stars": 2,
            "unlocked": streak >= 3,
            "color": "#CD7F32"
        },
        {
            "id": "chapter_5",
            "title": "Code Explorer",
            "desc": "Complete 5 course chapters",
            "tier": "Silver",
            "stars": 3,
            "unlocked": completed_chapters_count >= 5,
            "color": "#C0C0C0"
        },
        {
            "id": "quiz_master",
            "title": "Quiz Ace",
            "desc": "Complete 5 chapter quizzes",
            "tier": "Silver",
            "stars": 3,
            "unlocked": quiz_count >= 5,
            "color": "#C0C0C0"
        },
        {
            "id": "xp_1000",
            "title": "XP Warrior",
            "desc": "Earn 1,000 XP points",
            "tier": "Gold",
            "stars": 4,
            "unlocked": xp >= 1000,
            "color": "#FFD700"
        },
        {
            "id": "chapter_all",
            "title": "Python Master",
            "desc": "Complete all 16 chapters",
            "tier": "Diamond",
            "stars": 5,
            "unlocked": completed_chapters_count >= 16,
            "color": "#B9F2FF"
        }
    ]
    return badges
