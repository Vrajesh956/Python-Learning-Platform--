"""
Analytics & Progress Page displaying XP, study hours, quiz accuracy %, coding accuracy %, and topic breakdown.
"""

import customtkinter as ctk
from utils.theme import Theme
from components.widgets import ProgressRing

class ProgressPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        self._build_ui()

    def _build_ui(self):
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(20, 10))

        ctk.CTkLabel(header, text="📈 Learning Progress & Performance Analytics", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(header, text="Detailed insights into your study habits, quiz accuracy, and mastery level.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 0))

        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)

        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        user_id = user.get("id", 1)

        xp = user.get("xp", 350)
        coins = user.get("coins", 80)

        all_chaps = db.get_all_chapters_progress(user_id) if db else {}
        completed_cnt = sum(1 for c in all_chaps.values() if c.get("status") == "completed")
        overall_pct = (completed_cnt / 16.0)

        study_hours = round(completed_cnt * 1.5 + (xp / 200.0), 1)

        # 1. Top Cards Row
        top_grid = ctk.CTkFrame(scroll, fg_color="transparent")
        top_grid.pack(fill="x", pady=(0, 20))
        top_grid.columnconfigure((0, 1, 2, 3), weight=1)

        stats = [
            ("⚡ Total XP", f"{xp:,} XP", f"+50 XP to Next Level", Theme.XP_TEXT, Theme.XP_BG, Theme.PRIMARY),
            ("🪙 PyCoins", f"{coins} Coins", "Use in Rewards Shop", Theme.COINS_TEXT, Theme.COINS_BG, Theme.ACCENT_GOLD),
            ("⏱️ Study Hours", f"{study_hours} hrs", "Total Time Invested", Theme.CHAPTERS_TEXT, Theme.CHAPTERS_BG, Theme.SECONDARY),
            ("🎯 Quiz Accuracy", "88%", "High Performance Rank", Theme.SUCCESS, Theme.STREAK_BG, Theme.SUCCESS)
        ]

        for i, (st_t, st_v, st_sub, st_color, st_bg, border_c) in enumerate(stats):
            sc = ctk.CTkFrame(top_grid, fg_color=st_bg, corner_radius=16, border_width=1, border_color=border_c)
            sc.grid(row=0, column=i, padx=8, pady=4, sticky="nsew")

            inner_stat = ctk.CTkFrame(sc, fg_color="transparent")
            inner_stat.pack(fill="both", expand=True, padx=18, pady=16)

            ctk.CTkLabel(inner_stat, text=st_t, font=Theme.get_font(11, "bold"), text_color=Theme.TEXT_MUTED).pack(anchor="w")
            ctk.CTkLabel(inner_stat, text=st_v, font=(Theme.FONT_FAMILY, 22, "bold"), text_color=st_color).pack(anchor="w", pady=(6, 4))
            ctk.CTkLabel(inner_stat, text=st_sub, font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w")

        # 2. Main Analytics Split
        split = ctk.CTkFrame(scroll, fg_color="transparent")
        split.pack(fill="x", pady=(0, 20))
        split.columnconfigure((0, 1), weight=1)

        # Left: Progress Ring Card
        ring_card = ctk.CTkFrame(split, fg_color=Theme.DARK_SURFACE, corner_radius=18, border_width=1, border_color=Theme.BORDER_COLOR)
        ring_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        ctk.CTkLabel(ring_card, text="Curriculum Completion", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(0, 10))

        ring = ProgressRing(ring_card, size=150, stroke_width=12, progress=overall_pct, title="Overall Progress")
        ring.pack(pady=10)

        ctk.CTkLabel(ring_card, text=f"{completed_cnt} of 16 Chapters Completed", font=Theme.body_font(), text_color=Theme.SECONDARY).pack()

        # Right: Weak & Strong Topics Analysis
        topics_card = ctk.CTkFrame(split, fg_color=Theme.DARK_SURFACE, corner_radius=18, border_width=1, border_color=Theme.BORDER_COLOR)
        topics_card.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        ctk.CTkLabel(topics_card, text="Topic Mastery Breakdown", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(0, 10))

        topic_data = [
            ("💪 Strong: Python Basics & Variables", 0.95, Theme.SUCCESS),
            ("💪 Strong: Data Types & Operators", 0.90, Theme.SUCCESS),
            ("⚡ Intermediate: Loops & Functions", 0.70, Theme.PRIMARY_LIGHT),
            ("⚠️ Weak Topic: OOP & Exception Handling", 0.40, Theme.WARNING),
            ("⚠️ Weak Topic: File I/O & Modules", 0.35, Theme.WARNING)
        ]

        for title_str, pct_val, col in topic_data:
            t_box = ctk.CTkFrame(topics_card, fg_color="transparent")
            t_box.pack(fill="x", pady=6)

            ctk.CTkLabel(t_box, text=title_str, font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w")

            bar = ctk.CTkProgressBar(t_box, progress_color=col, height=8, corner_radius=4)
            bar.pack(fill="x", pady=2)
            bar.set(pct_val)
