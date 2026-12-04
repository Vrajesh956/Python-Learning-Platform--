"""
Registration Page for creating new PyMaster AI accounts stored in SQLite database.
"""

import customtkinter as ctk
from utils.theme import Theme

class RegisterPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        self._build_ui()

    def _build_ui(self):
        # Card Container
        card = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=24, border_width=1, border_color=Theme.BORDER_COLOR)
        card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.48, relheight=0.88)

        # Title
        title = ctk.CTkLabel(card, text="Create Your PyMaster Account", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN)
        title.pack(pady=(25, 5))

        subtitle = ctk.CTkLabel(card, text="Join thousands of developers learning Python 3.13", font=Theme.small_font(), text_color=Theme.TEXT_MUTED)
        subtitle.pack(pady=(0, 15))

        # Status Error/Success Label
        self.status_lbl = ctk.CTkLabel(card, text="", font=Theme.small_font(), text_color=Theme.ERROR)
        self.status_lbl.pack(pady=(0, 10))

        # Form Scroll Area
        form_frame = ctk.CTkScrollableFrame(card, fg_color="transparent", corner_radius=0)
        form_frame.pack(fill="both", expand=True, padx=30, pady=(0, 15))

        # Full Name
        ctk.CTkLabel(form_frame, text="Full Name", font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(5, 2))
        self.name_entry = ctk.CTkEntry(form_frame, placeholder_text="e.g. Alex Mercer", height=38, fg_color=Theme.DARK_CARD, border_width=1, border_color=Theme.BORDER_COLOR)
        self.name_entry.pack(fill="x", pady=(0, 10))

        # Username
        ctk.CTkLabel(form_frame, text="Username", font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(5, 2))
        self.user_entry = ctk.CTkEntry(form_frame, placeholder_text="e.g. alex_coder", height=38, fg_color=Theme.DARK_CARD, border_width=1, border_color=Theme.BORDER_COLOR)
        self.user_entry.pack(fill="x", pady=(0, 10))

        # Email Address
        ctk.CTkLabel(form_frame, text="Email Address", font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(5, 2))
        self.email_entry = ctk.CTkEntry(form_frame, placeholder_text="e.g. alex@example.com", height=38, fg_color=Theme.DARK_CARD, border_width=1, border_color=Theme.BORDER_COLOR)
        self.email_entry.pack(fill="x", pady=(0, 10))

        # Password
        ctk.CTkLabel(form_frame, text="Password", font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(5, 2))
        self.pass_entry = ctk.CTkEntry(form_frame, placeholder_text="••••••••", show="•", height=38, fg_color=Theme.DARK_CARD, border_width=1, border_color=Theme.BORDER_COLOR)
        self.pass_entry.pack(fill="x", pady=(0, 10))

        # Date of Birth (DOB)
        ctk.CTkLabel(form_frame, text="Date of Birth", font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(5, 2))
        self.dob_entry = ctk.CTkEntry(form_frame, placeholder_text="YYYY-MM-DD", height=38, fg_color=Theme.DARK_CARD, border_width=1, border_color=Theme.BORDER_COLOR)
        self.dob_entry.insert(0, "2002-05-15")
        self.dob_entry.pack(fill="x", pady=(0, 10))

        # Learning Level Dropdown
        ctk.CTkLabel(form_frame, text="Learning Level Track", font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(5, 2))
        selected_lvl = getattr(self.controller, "selected_level", "Beginner")
        self.level_combo = ctk.CTkOptionMenu(
            form_frame, 
            values=["Beginner", "Intermediate", "Advanced"], 
            height=38, 
            fg_color=Theme.DARK_CARD, 
            button_color=Theme.PRIMARY
        )
        self.level_combo.set(selected_lvl)
        self.level_combo.pack(fill="x", pady=(0, 15))

        # Submit Register Button
        reg_btn = ctk.CTkButton(
            card, 
            text="✨ Create Account & Start Learning", 
            font=Theme.subtitle_font(), 
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER,
            corner_radius=18,
            height=42,
            command=self._handle_register
        )
        reg_btn.pack(fill="x", padx=30, pady=(0, 10))

        # Footer Login Redirect
        login_link = ctk.CTkButton(
            card, 
            text="Already have an account? Log In here", 
            font=Theme.small_font(), 
            fg_color="transparent", 
            text_color=Theme.PRIMARY_LIGHT,
            command=lambda: self.controller.show_page("login")
        )
        login_link.pack(pady=(0, 20))

    def _handle_register(self):
        name = self.name_entry.get().strip()
        username = self.user_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.pass_entry.get().strip()
        dob = self.dob_entry.get().strip()
        level = self.level_combo.get()

        if not name or not username or not email or not password:
            self.status_lbl.configure(text="❌ Please fill in all required fields.", text_color=Theme.ERROR)
            return

        db = getattr(self.controller, "db", None)
        if db:
            success, msg, user = db.register_user(name, username, email, password, dob, level)
            if success:
                self.status_lbl.configure(text="✅ " + msg, text_color=Theme.SUCCESS)
                # Login user immediately
                self.controller.on_login_success(user)
            else:
                self.status_lbl.configure(text="❌ " + msg, text_color=Theme.ERROR)
