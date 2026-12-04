"""
Settings Page for managing application theme, notification preferences, profile details, and security passwords.
"""

import customtkinter as ctk
from utils.theme import Theme

class SettingsPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self._build_ui()

    def _build_ui(self):
        user = getattr(self.controller, "current_user", None) or {}

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(15, 8))
        ctk.CTkLabel(header, text="⚙️ Settings", font=(Theme.FONT_FAMILY, 20, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")

        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=16, pady=8)

        # --- Appearance ---
        app_card = self._make_card(scroll)
        ctk.CTkLabel(app_card, text="🎨 Appearance", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(anchor="w", pady=(0, 8))

        row = ctk.CTkFrame(app_card, fg_color="transparent")
        row.pack(fill="x", pady=4)
        ctk.CTkLabel(row, text="Theme:", font=Theme.body_font(), text_color=Theme.TEXT_MAIN).pack(side="left")
        self.theme_menu = ctk.CTkOptionMenu(row, values=["Dark Theme", "Calm Light Theme"],
            font=Theme.body_font(), dropdown_font=Theme.body_font(),
            fg_color=Theme.DARK_CARD, button_color=Theme.PRIMARY, button_hover_color=Theme.PRIMARY_HOVER,
            corner_radius=10, height=32, width=160, command=self._on_theme_select)
        self.theme_menu.pack(side="right")
        self.theme_menu.set(getattr(Theme, "current_theme", "Dark Theme"))

        row2 = ctk.CTkFrame(app_card, fg_color="transparent")
        row2.pack(fill="x", pady=4)
        ctk.CTkLabel(row2, text="Daily Notifications", font=Theme.body_font(), text_color=Theme.TEXT_MAIN).pack(side="left")
        self.notif_switch = ctk.CTkSwitch(row2, text="", fg_color=Theme.DARK_CARD, progress_color=Theme.PRIMARY)
        self.notif_switch.pack(side="right")
        self.notif_switch.select()

        # --- Profile ---
        prof_card = self._make_card(scroll)
        ctk.CTkLabel(prof_card, text="👤 Edit Profile", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(anchor="w", pady=(0, 8))

        self.name_entry = self._labeled_entry(prof_card, "Full Name", user.get("name", "Alex Mercer"))
        self.email_entry = self._labeled_entry(prof_card, "Email", user.get("email", "alex@pymaster.ai"))

        ctk.CTkLabel(prof_card, text="Learning Level", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w")
        self.level_combo = ctk.CTkOptionMenu(prof_card, values=["Beginner", "Intermediate", "Advanced"],
            fg_color=Theme.DARK_CARD, button_color=Theme.PRIMARY, height=34)
        self.level_combo.set(user.get("learning_level", "Beginner"))
        self.level_combo.pack(fill="x", pady=(2, 10))

        ctk.CTkButton(prof_card, text="Save Profile", fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER,
            height=34, command=self._save_profile).pack(anchor="w")
        self.prof_status = ctk.CTkLabel(prof_card, text="", font=Theme.small_font(), text_color=Theme.SUCCESS)
        self.prof_status.pack(anchor="w", pady=(4, 0))

        # --- Password ---
        pass_card = self._make_card(scroll)
        ctk.CTkLabel(pass_card, text="🔒 Change Password", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(anchor="w", pady=(0, 8))
        self.new_pass = self._labeled_entry(pass_card, "New Password", show="•")

        ctk.CTkButton(pass_card, text="Update Password", fg_color=Theme.DARK_CARD, hover_color=Theme.DARK_CARD_HOVER,
            height=34, command=self._save_password).pack(anchor="w")
        self.pass_status = ctk.CTkLabel(pass_card, text="", font=Theme.small_font(), text_color=Theme.SUCCESS)
        self.pass_status.pack(anchor="w", pady=(4, 0))

    # ── Helpers ──────────────────────────────────────────────────────────────

    def _make_card(self, parent):
        card = ctk.CTkFrame(parent, fg_color=Theme.DARK_SURFACE, corner_radius=14,
            border_width=1, border_color=Theme.BORDER_COLOR)
        card.pack(fill="x", pady=(0, 12))
        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=16, pady=14)
        return inner

    def _labeled_entry(self, parent, label, default="", show=None):
        ctk.CTkLabel(parent, text=label, font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w")
        kw = {"height": 34, "fg_color": Theme.DARK_CARD}
        if show:
            kw["show"] = show
        entry = ctk.CTkEntry(parent, **kw)
        if default:
            entry.insert(0, default)
        entry.pack(fill="x", pady=(2, 8))
        return entry

    # ── Callbacks ─────────────────────────────────────────────────────────────

    def _on_theme_select(self, theme_name):
        if hasattr(self.controller, "change_theme"):
            self.controller.change_theme(theme_name)

    def _save_profile(self):
        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        if db and user:
            db.update_user_profile(user.get("id", 1), self.name_entry.get().strip(),
                                   self.email_entry.get().strip(), self.level_combo.get())
            self.prof_status.configure(text="✅ Profile updated!", text_color=Theme.SUCCESS)
            self.controller.refresh_user_state()

    def _save_password(self):
        pwd = self.new_pass.get().strip()
        if not pwd:
            self.pass_status.configure(text="❌ Password cannot be empty.", text_color=Theme.ERROR)
            return
        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        if db and user:
            db.update_password(user.get("id", 1), pwd)
            self.pass_status.configure(text="✅ Password changed!", text_color=Theme.SUCCESS)
            self.new_pass.delete(0, "end")
