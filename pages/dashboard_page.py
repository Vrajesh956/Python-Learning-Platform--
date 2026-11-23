"""
Modern Dashboard Page displaying user profile, progress ring, daily challenge, streak, quote, continue learning, recent activity, upcoming quiz, and leaderboard.
"""

import customtkinter as ctk
from utils.theme import Theme
from utils.helpers import get_daily_quote, get_random_quote, calculate_level_xp
from components.widgets import ProgressRing

class DashboardPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        self._build_ui()

    def _build_ui(self):
        # Main Scrollable View
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=20)

        # Get User data & Progress
        user = getattr(self.controller, "current_user", None) or {}
        db = getattr(self.controller, "db", None)

        name = user.get("name", "Alex Mercer")
        level_str = user.get("learning_level", "Beginner")
        xp = user.get("xp", 350)
        coins = user.get("coins", 80)
        streak = user.get("daily_streak", 3)

        user_level, level_xp, max_level_xp = calculate_level_xp(xp)
        all_chaps = db.get_all_chapters_progress(user.get("id", 1)) if db else {}
        completed_cnt = sum(1 for c in all_chaps.values() if c.get("status") == "completed")
        overall_pct = (completed_cnt / 16.0)

        # 1. Welcome Hero Banner
        hero = ctk.CTkFrame(scroll, fg_color=Theme.DARK_SURFACE, corner_radius=18, border_width=1, border_color=Theme.BORDER_GLOW)
        hero.pack(fill="x", pady=(0, 20))

        hero_left = ctk.CTkFrame(hero, fg_color="transparent")
        hero_left.pack(side="left", padx=25, pady=20, fill="both", expand=True)

        ctk.CTkLabel(hero_left, text=f"Welcome back, {name}! 👋", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(hero_left, text=f"Track: {level_str} Level  |  Developer Rank: Level {user_level} PyMaster", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(anchor="w", pady=(2, 10))

        # Quote Card Box - Student Focus & Daily Motivation Hub
        quote_text = get_daily_quote()
        quote_card = ctk.CTkFrame(hero_left, fg_color=Theme.DARK_CARD, corner_radius=16, border_width=2, border_color=Theme.PRIMARY)
        quote_card.pack(fill="x", anchor="w", pady=(6, 0))

        quote_inner = ctk.CTkFrame(quote_card, fg_color="transparent")
        quote_inner.pack(fill="x", padx=16, pady=12)

        # Header Row with Title and Prominent CTA Button
        quote_header = ctk.CTkFrame(quote_inner, fg_color="transparent")
        quote_header.pack(fill="x", pady=(0, 6))

        ctk.CTkLabel(quote_header, text="💡 STUDENT MOTIVATION HUB", font=Theme.get_font(12, "bold"), text_color=Theme.ACCENT_GOLD).pack(side="left")

        def _shuffle_quote():
            new_q = get_random_quote()
            self.quote_label.configure(text=f'"{new_q}"')
            if hasattr(self.controller, "show_toast"):
                self.controller.show_toast("✨ Fresh Motivation Quote Loaded!")

        # High visibility vibrant shuffle button
        quote_btn = ctk.CTkButton(
            quote_header, 
            text="✨ Get New Quote", 
            font=Theme.get_font(12, "bold"), 
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER,
            text_color="#FFFFFF",
            corner_radius=12,
            width=140,
            height=32,
            command=_shuffle_quote
        )
        quote_btn.pack(side="right")

        self.quote_label = ctk.CTkLabel(
            quote_inner, 
            text=f'"{quote_text}"', 
            font=(Theme.FONT_FAMILY, 16, "bold"), 
            text_color=Theme.TEXT_MAIN, 
            wraplength=480, 
            justify="left"
        )
        self.quote_label.pack(anchor="w", pady=(4, 2))


        # Right Progress Ring
        ring_box = ctk.CTkFrame(hero, fg_color="transparent")
        ring_box.pack(side="right", padx=25, pady=15)
        
        self.ring = ProgressRing(ring_box, size=130, stroke_width=10, progress=overall_pct, title="Course Completion")
        self.ring.pack()

        # 2. Key Stats & Today's Goal Row (Full Glowing Padded Stat Boxes)
        stats_grid = ctk.CTkFrame(scroll, fg_color="transparent")
        stats_grid.pack(fill="x", pady=(0, 20))
        stats_grid.columnconfigure((0, 1, 2, 3), weight=1)

        stat_cards = [
            ("⚡ Experience", f"{xp:,} XP", f"+50 XP to Level {user_level+1}", Theme.XP_TEXT, Theme.XP_BG, Theme.PRIMARY),
            ("🪙 PyCoins", f"{coins} Coins", "Click to open Rewards Shop →", Theme.COINS_TEXT, Theme.COINS_BG, Theme.ACCENT_GOLD),
            ("🔥 Daily Streak", f"{streak} Days", "Streak protection Active", Theme.STREAK_TEXT, Theme.STREAK_BG, Theme.ERROR),
            ("📚 Chapters", f"{completed_cnt} / 16", f"{16 - completed_cnt} remaining", Theme.CHAPTERS_TEXT, Theme.CHAPTERS_BG, Theme.SECONDARY)
        ]

        for i, (st_title, st_val, st_sub, st_color, st_bg, border_c) in enumerate(stat_cards):
            sc = ctk.CTkFrame(stats_grid, fg_color=st_bg, corner_radius=16, border_width=1, border_color=border_c)
            sc.grid(row=0, column=i, padx=8, pady=4, sticky="nsew")

            inner_stat = ctk.CTkFrame(sc, fg_color="transparent")
            inner_stat.pack(fill="both", expand=True, padx=18, pady=16)

            ctk.CTkLabel(inner_stat, text=st_title, font=Theme.get_font(11, "bold"), text_color=Theme.TEXT_MUTED).pack(anchor="w")
            ctk.CTkLabel(inner_stat, text=st_val, font=(Theme.FONT_FAMILY, 22, "bold"), text_color=st_color).pack(anchor="w", pady=(6, 4))
            ctk.CTkLabel(inner_stat, text=st_sub, font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w")

            # Make PyCoins card clickable → opens Reward Shop
            if st_title == "🪙 PyCoins":
                sc.configure(cursor="hand2")
                sc.bind("<Button-1>", lambda e: self.controller.show_page("reward_shop"))
                for child in sc.winfo_children():
                    child.bind("<Button-1>", lambda e: self.controller.show_page("reward_shop"))
                    for grandchild in child.winfo_children():
                        grandchild.bind("<Button-1>", lambda e: self.controller.show_page("reward_shop"))

        # 3. Two Column Layout: Main Learning & Side Activity
        two_col = ctk.CTkFrame(scroll, fg_color="transparent")
        two_col.pack(fill="x")
        two_col.columnconfigure(0, weight=6)
        two_col.columnconfigure(1, weight=4)

        col_left = ctk.CTkFrame(two_col, fg_color="transparent")
        col_left.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        col_right = ctk.CTkFrame(two_col, fg_color="transparent")
        col_right.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        # --- LEFT COLUMN: Continue Learning & Daily Challenge ---
        # Continue Learning Card Box
        cont_card = ctk.CTkFrame(col_left, fg_color=Theme.DARK_SURFACE, corner_radius=18, border_width=1, border_color=Theme.BORDER_COLOR)
        cont_card.pack(fill="x", pady=(0, 20))

        cont_inner = ctk.CTkFrame(cont_card, fg_color="transparent")
        cont_inner.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(cont_inner, text="▶ CONTINUE LEARNING", font=Theme.small_font(), text_color=Theme.SECONDARY).pack(anchor="w")
        ctk.CTkLabel(cont_inner, text="Chapter 1: Python Basics & Syntax Setup", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(4, 5))
        ctk.CTkLabel(cont_inner, text="Master variables, print functions, indentation, and standard code structure.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(0, 15))

        resume_btn = ctk.CTkButton(
            cont_inner, 
            text="Resume Chapter 1", 
            font=Theme.subtitle_font(), 
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER,
            corner_radius=14,
            height=42,
            command=lambda: self.controller.open_chapter(1)
        )
        resume_btn.pack(anchor="w")

        # Daily Challenge Card Box
        chal_card = ctk.CTkFrame(col_left, fg_color=Theme.DARK_SURFACE, corner_radius=18, border_width=1, border_color=Theme.BORDER_COLOR)
        chal_card.pack(fill="x")

        chal_inner = ctk.CTkFrame(chal_card, fg_color="transparent")
        chal_inner.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(chal_inner, text="🎯 TODAY'S DAILY CHALLENGE", font=Theme.small_font(), text_color=Theme.ACCENT_GOLD).pack(anchor="w")
        ctk.CTkLabel(chal_inner, text="Reverse a String in Python", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(4, 5))
        ctk.CTkLabel(chal_inner, text="Write a function string_reverse(s) using extended slice syntax `s[::-1]`.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(0, 15))

        chal_btn = ctk.CTkButton(
            chal_inner, 
            text="Solve Challenge (+50 XP)", 
            font=Theme.get_font(12, "bold"), 
            fg_color=Theme.DARK_CARD, 
            hover_color=Theme.DARK_CARD_HOVER,
            corner_radius=14,
            height=40,
            command=lambda: self.controller.show_page("coding_practice")
        )
        chal_btn.pack(anchor="w")

        # --- RIGHT COLUMN: Upcoming Quiz & Leaderboard ---
        # Upcoming Quiz Card Box
        quiz_card = ctk.CTkFrame(col_right, fg_color=Theme.DARK_SURFACE, corner_radius=18, border_width=1, border_color=Theme.BORDER_COLOR)
        quiz_card.pack(fill="x", pady=(0, 20))

        quiz_inner = ctk.CTkFrame(quiz_card, fg_color="transparent")
        quiz_inner.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(quiz_inner, text="⏱️ UPCOMING QUIZ", font=Theme.small_font(), text_color="#EF4444").pack(anchor="w")
        ctk.CTkLabel(quiz_inner, text="Python Variables & Operators Quiz", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(4, 5))
        ctk.CTkLabel(quiz_inner, text="10 Timed Questions  |  Pass score: 70%", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(0, 15))

        take_quiz_btn = ctk.CTkButton(
            quiz_inner, 
            text="Take Quiz Now", 
            font=Theme.get_font(12, "bold"), 
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER,
            corner_radius=14,
            height=40,
            command=lambda: self.controller.show_page("mcq")
        )
        take_quiz_btn.pack(fill="x")

        # Leaderboard Card Box
        lead_card = ctk.CTkFrame(col_right, fg_color=Theme.DARK_SURFACE, corner_radius=18, border_width=1, border_color=Theme.BORDER_COLOR)
        lead_card.pack(fill="x")

        lead_inner = ctk.CTkFrame(lead_card, fg_color="transparent")
        lead_inner.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(lead_inner, text="🏆 TOP LEARNERS LEADERBOARD", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(0, 10))

        leaderboard_data = db.get_leaderboard(5) if db else []
        if not leaderboard_data:
            leaderboard_data = [
                {"name": name, "username": user.get("username", "alex"), "xp": xp, "coins": coins},
                {"name": "Sarah Connor", "username": "sarah_c", "xp": 1450, "coins": 210},
                {"name": "Devin AI", "username": "devin", "xp": 1200, "coins": 180},
                {"name": "Jordan Belfort", "username": "jordan", "xp": 980, "coins": 140},
                {"name": "Elena Rostova", "username": "elena", "xp": 820, "coins": 95}
            ]

        for rank, item in enumerate(leaderboard_data, 1):
            row_frame = ctk.CTkFrame(lead_inner, fg_color=Theme.DARK_CARD if rank%2==1 else "transparent", corner_radius=10, border_width=1 if rank==1 else 0, border_color=Theme.BORDER_GLOW if rank==1 else Theme.BORDER_COLOR)
            row_frame.pack(fill="x", pady=3, padx=2)

            rank_symbol = "🥇" if rank==1 else ("🥈" if rank==2 else ("🥉" if rank==3 else f"#{rank}"))
            ctk.CTkLabel(row_frame, text=rank_symbol, font=Theme.small_font(), width=30).pack(side="left", padx=8, pady=6)
            ctk.CTkLabel(row_frame, text=item["name"], font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(side="left", padx=5)
            ctk.CTkLabel(row_frame, text=f"⚡ {item['xp']:,} XP", font=Theme.small_font(), text_color=Theme.PRIMARY_LIGHT).pack(side="right", padx=10)

