"""
Login Page with SQLite authentication, error feedback, and remember-me persistence.
"""

import customtkinter as ctk
from utils.theme import Theme

class LoginPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        self._build_ui()

    def _build_ui(self):
        # Card Container
        card = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=24, border_width=1, border_color=Theme.BORDER_COLOR)
        card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.42, relheight=0.75)

        # Title
        title = ctk.CTkLabel(card, text="Welcome Back! 🐍", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN)
        title.pack(pady=(35, 5))

        subtitle = ctk.CTkLabel(card, text="Sign in to continue your Python journey", font=Theme.small_font(), text_color=Theme.TEXT_MUTED)
        subtitle.pack(pady=(0, 20))

        # Status Label
        self.status_lbl = ctk.CTkLabel(card, text="", font=Theme.small_font(), text_color=Theme.ERROR)
        self.status_lbl.pack(pady=(0, 10))

        # Form Controls Container
        form_frame = ctk.CTkFrame(card, fg_color="transparent")
        form_frame.pack(fill="x", padx=40)

        # Username / Email
        ctk.CTkLabel(form_frame, text="Username or Email", font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(5, 2))
        self.user_entry = ctk.CTkEntry(form_frame, placeholder_text="Enter username or email...", height=40, fg_color=Theme.DARK_CARD, border_width=1, border_color=Theme.BORDER_COLOR)
        self.user_entry.insert(0, "alex")
        self.user_entry.pack(fill="x", pady=(0, 15))

        # Password
        ctk.CTkLabel(form_frame, text="Password", font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(5, 2))
        self.pass_entry = ctk.CTkEntry(form_frame, placeholder_text="••••••••", show="•", height=40, fg_color=Theme.DARK_CARD, border_width=1, border_color=Theme.BORDER_COLOR)
        self.pass_entry.insert(0, "password123")
        self.pass_entry.pack(fill="x", pady=(0, 15))

        # Remember Me Checkbox
        self.remember_var = ctk.BooleanVar(value=True)
        self.remember_cb = ctk.CTkCheckBox(
            form_frame, 
            text="Remember me on this computer", 
            variable=self.remember_var, 
            font=Theme.small_font(), 
            text_color=Theme.TEXT_MUTED,
            fg_color=Theme.PRIMARY,
            hover_color=Theme.PRIMARY_HOVER
        )
        self.remember_cb.pack(anchor="w", pady=(0, 20))

        # Submit Login Button
        login_btn = ctk.CTkButton(
            card, 
            text="🔑 Sign In", 
            font=Theme.subtitle_font(), 
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER,
            corner_radius=18,
            height=44,
            command=self._handle_login
        )
        login_btn.pack(fill="x", padx=40, pady=(0, 15))

        # Register Redirect Link
        reg_link = ctk.CTkButton(
            card, 
            text="Don't have an account? Register Now", 
            font=Theme.small_font(), 
            fg_color="transparent", 
            text_color=Theme.PRIMARY_LIGHT,
            command=lambda: self.controller.show_page("register")
        )
        reg_link.pack(pady=(0, 25))

    def _handle_login(self):
        user_input = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()
        remember = self.remember_var.get()

        if not user_input or not password:
            self.status_lbl.configure(text="❌ Please enter your username/email and password.", text_color=Theme.ERROR)
            return

        db = getattr(self.controller, "db", None)
        if db:
            success, msg, user = db.login_user(user_input, password, remember_me=remember)
            if success:
                self.status_lbl.configure(text="✅ " + msg, text_color=Theme.SUCCESS)
                self.controller.on_login_success(user)
            else:
                self.status_lbl.configure(text="❌ " + msg, text_color=Theme.ERROR)
