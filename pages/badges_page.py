"""
Badges & Achievements Showcase page displaying Bronze, Silver, Gold, and Diamond tiers with 5-star ratings.
"""

import customtkinter as ctk
from utils.theme import Theme
from utils.helpers import evaluate_badges

class BadgesPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        self._build_ui()

    def _build_ui(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(20, 10))

        ctk.CTkLabel(header, text="🏆 Developer Badges & Achievement Showcase", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(header, text="Earn badges across Bronze, Silver, Gold, and Diamond tiers as you learn.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 0))

        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)
        scroll.columnconfigure((0, 1, 2), weight=1)

        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        user_id = user.get("id", 1)

        xp = user.get("xp", 350)
        streak = user.get("daily_streak", 3)

        all_chaps = db.get_all_chapters_progress(user_id) if db else {}
        completed_cnt = sum(1 for c in all_chaps.values() if c.get("status") == "completed")

        badges_data = evaluate_badges(xp, completed_cnt, 3, streak)

        for idx, b in enumerate(badges_data):
            r = idx // 3
            c = idx % 3

            unlocked = b["unlocked"]
            tier_color = b["color"]

            card = ctk.CTkFrame(
                scroll, 
                fg_color=Theme.DARK_SURFACE if unlocked else "#141420", 
                corner_radius=16,
                border_width=1,
                border_color=tier_color if unlocked else Theme.BORDER_COLOR
            )
            card.grid(row=r, column=c, padx=8, pady=8, sticky="nsew")

            card_inner = ctk.CTkFrame(card, fg_color="transparent")
            card_inner.pack(fill="both", expand=True, padx=16, pady=16)

            # Icon & Tier
            card_top = ctk.CTkFrame(card_inner, fg_color="transparent")
            card_top.pack(fill="x", pady=(0, 5))

            ctk.CTkLabel(card_top, text="🎖️", font=("Segoe UI", 32)).pack(side="left")
            ctk.CTkLabel(card_top, text=b["tier"], font=Theme.small_font(), text_color=tier_color, fg_color="#1E1E30", corner_radius=10, padx=8, pady=2).pack(side="right")

            # Title & Desc
            ctk.CTkLabel(card_inner, text=b["title"], font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN if unlocked else Theme.TEXT_MUTED).pack(anchor="w", pady=(5, 2))
            ctk.CTkLabel(card_inner, text=b["desc"], font=Theme.small_font(), text_color=Theme.TEXT_MUTED, wraplength=220, justify="left").pack(anchor="w", pady=(0, 10))

            # 5-Star Rating Indicator
            stars_frame = ctk.CTkFrame(card_inner, fg_color="transparent")
            stars_frame.pack(anchor="w", pady=(0, 8))

            star_count = b["stars"]
            stars_str = "★" * star_count + "☆" * (5 - star_count)
            ctk.CTkLabel(stars_frame, text=f"Rating: {stars_str}", font=("Segoe UI", 12, "bold"), text_color=Theme.ACCENT_GOLD if unlocked else Theme.TEXT_MUTED).pack(side="left")

            # Status Badge
            status_text = "Unlocked ✅" if unlocked else "Locked 🔒"
            status_bg = "#122A20" if unlocked else "#1E1E2C"
            status_color = Theme.SUCCESS if unlocked else Theme.TEXT_MUTED

            ctk.CTkLabel(card_inner, text=status_text, font=Theme.small_font(), text_color=status_color, fg_color=status_bg, corner_radius=8, padx=8, pady=2).pack(anchor="w")

