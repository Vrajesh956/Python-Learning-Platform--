"""
Top Header component displaying page title, search bar, user XP, coins, streak, and profile avatar.
"""

import customtkinter as ctk
from utils.theme import Theme

class Header(ctk.CTkFrame):
    def __init__(self, parent, controller, title="Dashboard", **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_SURFACE, height=65, corner_radius=0, **kwargs)
        self.controller = controller
        self.pack_propagate(False)

        # Left Container: Title & Subtitle
        left_box = ctk.CTkFrame(self, fg_color="transparent")
        left_box.pack(side="left", padx=20, pady=10)

        self.title_label = ctk.CTkLabel(
            left_box, 
            text=title, 
            font=Theme.title_font(), 
            text_color=Theme.TEXT_MAIN
        )
        self.title_label.pack(anchor="w")

        # Right Container: Stats, Theme Picker & Profile
        right_box = ctk.CTkFrame(self, fg_color="transparent")
        right_box.pack(side="right", padx=15, pady=10)

        # User stats from controller
        user = getattr(controller, "current_user", None) or {}
        xp = user.get("xp", 100)
        coins = user.get("coins", 50)
        streak = user.get("daily_streak", 1)
        name = user.get("name", "Student")

        # Streak Pill Box
        streak_pill = ctk.CTkFrame(right_box, fg_color="#2B161B", corner_radius=14, border_width=1, border_color="#EF4444")
        streak_pill.pack(side="left", padx=3)
        ctk.CTkLabel(streak_pill, text=f"🔥 {streak}d", font=Theme.small_font(), text_color="#EF4444", fg_color="transparent").pack(padx=8, pady=4)

        # XP Pill Box
        xp_pill = ctk.CTkFrame(right_box, fg_color="#1E1A3A", corner_radius=14, border_width=1, border_color=Theme.PRIMARY)
        xp_pill.pack(side="left", padx=3)
        self.xp_label = ctk.CTkLabel(xp_pill, text=f"⚡ {xp:,} XP", font=Theme.small_font(), text_color=Theme.PRIMARY_LIGHT, fg_color="transparent")
        self.xp_label.pack(padx=8, pady=4)

        # Coins Pill Box (clickable → opens Reward Shop)
        coins_pill = ctk.CTkFrame(right_box, fg_color="#2A2012", corner_radius=14, border_width=1, border_color=Theme.ACCENT_GOLD, cursor="hand2")
        coins_pill.pack(side="left", padx=3)
        self.coins_label = ctk.CTkLabel(coins_pill, text=f"🪙 {coins}", font=Theme.small_font(), text_color=Theme.ACCENT_GOLD, fg_color="transparent", cursor="hand2")
        self.coins_label.pack(padx=8, pady=4)
        coins_pill.bind("<Button-1>", lambda e: controller.show_page("reward_shop"))
        self.coins_label.bind("<Button-1>", lambda e: controller.show_page("reward_shop"))

        # Theme Selector Button (Displays ONLY the opposite theme to switch to)
        current = getattr(Theme, "current_theme", "Dark Theme")
        target_theme = "Calm Light Theme" if current == "Dark Theme" else "Dark Theme"
        btn_icon = "☀️" if target_theme == "Calm Light Theme" else "🌙"
        
        self.theme_btn = ctk.CTkButton(
            right_box,
            text=f"{btn_icon} {target_theme}",
            font=Theme.small_font(),
            fg_color=Theme.DARK_CARD,
            hover_color=Theme.DARK_CARD_HOVER,
            text_color=Theme.TEXT_MAIN,
            border_width=1,
            border_color=Theme.BORDER_COLOR,
            corner_radius=14,
            height=32,
            width=140,
            command=lambda: self._on_theme_change(target_theme)
        )
        self.theme_btn.pack(side="left", padx=6)

        # Notifications Button
        notif_btn = ctk.CTkButton(
            right_box, 
            text="🔔", 
            width=32, 
            height=32, 
            corner_radius=16, 
            fg_color=Theme.DARK_CARD, 
            hover_color=Theme.DARK_CARD_HOVER,
            command=self._show_notifications
        )
        notif_btn.pack(side="left", padx=4)

        # Profile Button / Avatar
        profile_btn = ctk.CTkButton(
            right_box, 
            text=f"👤 {name.split()[0]}", 
            font=Theme.subtitle_font(), 
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER, 
            corner_radius=16,
            height=32,
            command=lambda: controller.show_page("settings")
        )
        profile_btn.pack(side="left", padx=4)

    def _on_theme_change(self, theme_choice):
        if hasattr(self.controller, "change_theme"):
            self.controller.change_theme(theme_choice)

    def _show_notifications(self):
        if hasattr(self.controller, "show_toast"):
            self.controller.show_toast("🔔 Daily Reminder: Complete today's goal to keep your 5-day streak alive!")

    def update_user_stats(self, xp, coins):
        self.xp_label.configure(text=f"⚡ {xp:,} XP")
        self.coins_label.configure(text=f"🪙 {coins}")
