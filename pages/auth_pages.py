"""
Merged Onboarding & Auth Pages:
  SplashPage, WelcomePage, IntroPages, LevelSelectPage, LoginPage, RegisterPage
"""

import time
import threading
import customtkinter as ctk
from utils.theme import Theme


# ─────────────────────────────────────────────
# SPLASH PAGE
# ─────────────────────────────────────────────
class SplashPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self._build_ui()
        self._start_loading()

    def _build_ui(self):
        center_frame = ctk.CTkFrame(self, fg_color="transparent")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(center_frame, text="🐍", font=("Segoe UI", 80)).pack(pady=(0, 10))
        ctk.CTkLabel(center_frame, text="PyMaster AI", font=(Theme.FONT_FAMILY, 36, "bold"), text_color=Theme.PRIMARY_LIGHT).pack()
        ctk.CTkLabel(center_frame, text="Next-Gen Python Learning Environment", font=Theme.subtitle_font(), text_color=Theme.TEXT_MUTED).pack(pady=(0, 30))

        self.progress_bar = ctk.CTkProgressBar(center_frame, width=320, height=12, corner_radius=6, progress_color=Theme.PRIMARY)
        self.progress_bar.pack(pady=10)
        self.progress_bar.set(0)

        self.status_lbl = ctk.CTkLabel(center_frame, text="Initializing database & modules...", font=Theme.small_font(), text_color=Theme.TEXT_MUTED)
        self.status_lbl.pack()

    def _start_loading(self):
        steps = [
            (300,  0.2, "Loading core modules..."),
            (600,  0.4, "Connecting SQLite database..."),
            (900,  0.6, "Loading Python curriculum & exercises..."),
            (1200, 0.8, "Preparing AI Assistant engine..."),
            (1500, 1.0, "Ready!")
        ]
        for delay, val, msg in steps:
            self.after(delay, lambda v=val, m=msg: self._update_progress(v, m))
        self.after(1900, self._on_finish)

    def _update_progress(self, val, msg):
        self.progress_bar.set(val)
        self.status_lbl.configure(text=msg)

    def _on_finish(self):
        if hasattr(self.controller, "check_session_and_route"):
            self.controller.check_session_and_route()


# ─────────────────────────────────────────────
# WELCOME PAGE
# ─────────────────────────────────────────────
class WelcomePage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self._build_ui()

    def _build_ui(self):
        card = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=24, border_width=1, border_color=Theme.BORDER_COLOR)
        card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.85, relheight=0.85)

        ctk.CTkLabel(card, text="✨ WELCOME TO THE FUTURE OF PYTHON LEARNING",
                     font=Theme.get_font(11, "bold"), text_color=Theme.SECONDARY,
                     fg_color="#19383A", corner_radius=12, padx=12, pady=4).pack(pady=(40, 15))

        ctk.CTkLabel(card, text="Master Python 3.13 & AI Development\nwith PyMaster AI",
                     font=(Theme.FONT_FAMILY, 32, "bold"), text_color=Theme.TEXT_MAIN, justify="center").pack(pady=(0, 15))

        ctk.CTkLabel(card,
                     text="An all-in-one desktop learning ecosystem featuring 16 interactive chapters, embedded VLC video lessons,\n"
                          "built-in Python IDE, ChatGPT AI coding assistant, MCQ quizzes, coding practice, and certified badges.",
                     font=Theme.body_font(), text_color=Theme.TEXT_MUTED, justify="center").pack(pady=(0, 30))

        features_frame = ctk.CTkFrame(card, fg_color="transparent")
        features_frame.pack(fill="x", padx=60, pady=(0, 40))
        features_frame.columnconfigure((0, 1, 2), weight=1)

        feats = [
            ("📚 Interactive Curriculum", "16 structured chapters covering Basics to OOP & Libraries."),
            ("🤖 AI Tutor & Debugger",    "Instant code line explanations and automated bug detection."),
            ("🏆 Certifications & Badges","Earn XP, unlock badges, and generate official PDF certificates.")
        ]
        for i, (f_title, f_desc) in enumerate(feats):
            f_card = ctk.CTkFrame(features_frame, fg_color=Theme.DARK_CARD, corner_radius=16)
            f_card.grid(row=0, column=i, padx=10, sticky="ew")
            ctk.CTkLabel(f_card, text=f_title, font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(anchor="w", pady=(0, 5))
            ctk.CTkLabel(f_card, text=f_desc, font=Theme.small_font(), text_color=Theme.TEXT_MUTED, wraplength=200, justify="left").pack(anchor="w")

        btn_frame = ctk.CTkFrame(card, fg_color="transparent")
        btn_frame.pack(pady=(0, 30))

        ctk.CTkButton(btn_frame, text="🚀 Get Started (Introduction)", font=Theme.subtitle_font(),
                      fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER,
                      corner_radius=20, height=45, width=240,
                      command=lambda: self.controller.show_page("intro")).pack(side="left", padx=10)

        ctk.CTkButton(btn_frame, text="🔑 Already Have an Account? Login", font=Theme.subtitle_font(),
                      fg_color=Theme.DARK_CARD, hover_color=Theme.DARK_CARD_HOVER,
                      corner_radius=20, height=45, width=260,
                      command=lambda: self.controller.show_page("login")).pack(side="left", padx=10)


# ─────────────────────────────────────────────
# INTRO PAGES (3-step carousel)
# ─────────────────────────────────────────────
_INTRO_SLIDES = [
    {
        "icon": "📖",
        "title": "1. Learn Python Step-by-Step",
        "subtitle": "Comprehensive 16-Chapter Curriculum",
        "desc": "Dive into structured video lessons powered by embedded VLC player, concise short notes, visual code examples, and interactive flip flashcards for rapid retention."
    },
    {
        "icon": "💻",
        "title": "2. Practice & Code in Real-Time",
        "subtitle": "Built-in Python IDE & Problem Library",
        "desc": "Write, run, and debug code directly inside our built-in IDE. Test your logic against automated test cases across Easy, Medium, and Hard coding challenges."
    },
    {
        "icon": "🤖",
        "title": "3. Intelligent AI Assistant & Tutor",
        "subtitle": "Your Personal 24/7 Python Mentor",
        "desc": "Stuck on a tricky error or syntax bug? Ask PyMaster AI! Get real-time line-by-line explanations, instant code debugging, and tailored learning guidance."
    }
]

class IntroPages(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self.current_step = 0
        self._build_ui()

    def _build_ui(self):
        self.card = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=24, border_width=1, border_color=Theme.BORDER_COLOR)
        self.card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.75, relheight=0.75)

        self.step_label  = ctk.CTkLabel(self.card, text="Step 1 of 3", font=Theme.small_font(), text_color=Theme.SECONDARY)
        self.step_label.pack(pady=(30, 5))
        self.icon_label  = ctk.CTkLabel(self.card, text="", font=("Segoe UI", 72))
        self.icon_label.pack(pady=10)
        self.title_label = ctk.CTkLabel(self.card, text="", font=(Theme.FONT_FAMILY, 26, "bold"), text_color=Theme.TEXT_MAIN)
        self.title_label.pack(pady=5)
        self.sub_label   = ctk.CTkLabel(self.card, text="", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT)
        self.sub_label.pack(pady=(0, 15))
        self.desc_label  = ctk.CTkLabel(self.card, text="", font=Theme.body_font(), text_color=Theme.TEXT_MUTED, wraplength=480, justify="center")
        self.desc_label.pack(pady=(0, 20))

        self.dots_frame = ctk.CTkFrame(self.card, fg_color="transparent")
        self.dots_frame.pack(pady=10)
        self.dots = []
        for i in range(3):
            dot = ctk.CTkLabel(self.dots_frame, text="●", font=("Segoe UI", 16),
                               text_color=Theme.PRIMARY if i == 0 else Theme.DARK_CARD)
            dot.pack(side="left", padx=4)
            self.dots.append(dot)

        footer = ctk.CTkFrame(self.card, fg_color="transparent")
        footer.pack(side="bottom", fill="x", padx=40, pady=30)

        self.prev_btn = ctk.CTkButton(footer, text="◀ Previous", width=110,
                                      fg_color=Theme.DARK_CARD, hover_color=Theme.DARK_CARD_HOVER,
                                      command=self._prev_slide)
        self.prev_btn.pack(side="left")

        ctk.CTkButton(footer, text="Skip to Level Select", width=140,
                      fg_color="transparent", text_color=Theme.TEXT_MUTED,
                      command=lambda: self.controller.show_page("level_select")).pack(side="left", expand=True)

        self.next_btn = ctk.CTkButton(footer, text="Next ▶", width=140,
                                      fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER,
                                      command=self._next_slide)
        self.next_btn.pack(side="right")

        self._render_slide()

    def _render_slide(self):
        data = _INTRO_SLIDES[self.current_step]
        self.step_label.configure(text=f"Step {self.current_step + 1} of 3")
        self.icon_label.configure(text=data["icon"])
        self.title_label.configure(text=data["title"])
        self.sub_label.configure(text=data["subtitle"])
        self.desc_label.configure(text=data["desc"])
        for i, dot in enumerate(self.dots):
            dot.configure(text_color=Theme.PRIMARY if i == self.current_step else Theme.DARK_CARD)
        self.prev_btn.configure(state="normal" if self.current_step > 0 else "disabled")
        if self.current_step == 2:
            self.next_btn.configure(text="🎯 Choose Level", fg_color=Theme.SECONDARY, hover_color=Theme.SECONDARY_HOVER)
        else:
            self.next_btn.configure(text="Next ▶", fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER)

    def _next_slide(self):
        if self.current_step < 2:
            self.current_step += 1
            self._render_slide()
        else:
            self.controller.show_page("level_select")

    def _prev_slide(self):
        if self.current_step > 0:
            self.current_step -= 1
            self._render_slide()


# ─────────────────────────────────────────────
# LEVEL SELECT PAGE
# ─────────────────────────────────────────────
_LEVELS = [
    {"id": "Beginner",     "icon": "🌱", "name": "Beginner Level",     "badge": "For New coders",
     "desc": "No prior experience required. Learn fundamental syntax, variables, data types, if conditions, and basic loops step-by-step."},
    {"id": "Intermediate", "icon": "⚡", "name": "Intermediate Level",  "badge": "For Core Learners",
     "desc": "Master functions, list comprehensions, dictionary operations, file handling, exception handling, and Object-Oriented Programming (OOP)."},
    {"id": "Advanced",     "icon": "🚀", "name": "Advanced Level",      "badge": "For Experienced Devs",
     "desc": "Build real-world projects, explore NumPy, Pandas, Matplotlib, Web Scraping, Flask, Django, and AI tool integrations."}
]

class LevelSelectPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self.selected_level = "Beginner"
        self._build_ui()

    def _build_ui(self):
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(pady=(40, 20))
        ctk.CTkLabel(header_frame, text="Select Your Python Learning Path",
                     font=(Theme.FONT_FAMILY, 28, "bold"), text_color=Theme.TEXT_MAIN).pack()
        ctk.CTkLabel(header_frame, text="We will customize your daily challenges, quiz difficulty, and recommendation engine accordingly.",
                     font=Theme.subtitle_font(), text_color=Theme.TEXT_MUTED).pack(pady=5)

        cards_container = ctk.CTkFrame(self, fg_color="transparent")
        cards_container.pack(fill="x", padx=60, pady=20)
        cards_container.columnconfigure((0, 1, 2), weight=1)

        self.card_widgets = {}
        for i, lvl in enumerate(_LEVELS):
            is_selected = (lvl["id"] == self.selected_level)
            card = ctk.CTkFrame(cards_container,
                                fg_color=Theme.DARK_SURFACE if is_selected else Theme.DARK_CARD,
                                border_width=2 if is_selected else 1,
                                border_color=Theme.PRIMARY if is_selected else Theme.BORDER_COLOR,
                                corner_radius=18)
            card.grid(row=0, column=i, padx=10, pady=5, sticky="nsew")

            card_inner = ctk.CTkFrame(card, fg_color="transparent")
            card_inner.pack(fill="both", expand=True, padx=20, pady=20)

            ctk.CTkLabel(card_inner, text=lvl["icon"], font=("Segoe UI", 44)).pack(pady=(0, 10))
            ctk.CTkLabel(card_inner, text=lvl["name"], font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(pady=2)
            ctk.CTkLabel(card_inner, text=lvl["badge"], font=Theme.small_font(), text_color=Theme.SECONDARY,
                         fg_color="#0F2630", corner_radius=10, padx=8, pady=2).pack(pady=(0, 10))
            ctk.CTkLabel(card_inner, text=lvl["desc"], font=Theme.small_font(), text_color=Theme.TEXT_MUTED,
                         wraplength=220, justify="center").pack(pady=(0, 18), expand=True)

            select_btn = ctk.CTkButton(card_inner,
                                       text="Selected ✓" if is_selected else "Select Level",
                                       font=Theme.get_font(12, "bold"),
                                       fg_color=Theme.PRIMARY if is_selected else Theme.DARK_CARD_HOVER,
                                       hover_color=Theme.PRIMARY_HOVER, corner_radius=14, height=38,
                                       command=lambda lid=lvl["id"]: self._select_level(lid))
            select_btn.pack(fill="x")
            self.card_widgets[lvl["id"]] = (card, select_btn)

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=30)
        ctk.CTkButton(btn_frame, text="Continue to Account Creation ➔",
                      font=Theme.subtitle_font(), fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER,
                      corner_radius=20, height=45, width=280, command=self._on_continue).pack()

    def _select_level(self, level_id):
        self.selected_level = level_id
        for lid, (card, btn) in self.card_widgets.items():
            is_sel = (lid == level_id)
            card.configure(fg_color=Theme.DARK_SURFACE if is_sel else Theme.DARK_CARD,
                           border_width=2 if is_sel else 1,
                           border_color=Theme.PRIMARY if is_sel else Theme.BORDER_COLOR)
            btn.configure(text="Selected ✓" if is_sel else "Select Level",
                          fg_color=Theme.PRIMARY if is_sel else Theme.DARK_CARD_HOVER)

    def _on_continue(self):
        if hasattr(self.controller, "set_selected_level"):
            self.controller.set_selected_level(self.selected_level)
        self.controller.show_page("register")


# ─────────────────────────────────────────────
# LOGIN PAGE
# ─────────────────────────────────────────────
class LoginPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self.show_password = False
        self._build_ui()

    def _build_ui(self):
        card = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=24,
                            border_width=1, border_color=Theme.BORDER_COLOR, width=460, height=580)
        card.place(relx=0.5, rely=0.5, anchor="center")
        card.pack_propagate(False)

        ctk.CTkLabel(card, text="Welcome Back! 🐍", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(pady=(28, 4))
        ctk.CTkLabel(card, text="Sign in to access your PyMaster AI workspace", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(pady=(0, 12))

        self.status_lbl = ctk.CTkLabel(card, text="", font=Theme.small_font(), text_color=Theme.ERROR)
        self.status_lbl.pack(pady=(0, 6))

        form_frame = ctk.CTkFrame(card, fg_color="transparent")
        form_frame.pack(fill="x", padx=38)

        ctk.CTkLabel(form_frame, text="Username or Email", font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(4, 2))
        self.user_entry = ctk.CTkEntry(form_frame, placeholder_text="Enter username or email...", height=40,
                                       fg_color=Theme.DARK_CARD, border_width=1, border_color=Theme.BORDER_COLOR)
        self.user_entry.pack(fill="x", pady=(0, 12))
        self.user_entry.bind("<Return>", lambda e: self._handle_login())

        ctk.CTkLabel(form_frame, text="Password", font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(4, 2))
        pass_row = ctk.CTkFrame(form_frame, fg_color="transparent")
        pass_row.pack(fill="x", pady=(0, 12))

        self.pass_entry = ctk.CTkEntry(pass_row, placeholder_text="Enter password...", show="•", height=40,
                                       fg_color=Theme.DARK_CARD, border_width=1, border_color=Theme.BORDER_COLOR)
        self.pass_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.pass_entry.bind("<Return>", lambda e: self._handle_login())

        self.toggle_pass_btn = ctk.CTkButton(
            pass_row, text="👁", width=42, height=40,
            fg_color=Theme.DARK_CARD, hover_color=Theme.DARK_CARD_HOVER,
            border_width=1, border_color=Theme.BORDER_COLOR,
            command=self._toggle_password
        )
        self.toggle_pass_btn.pack(side="right")

        self.remember_var = ctk.BooleanVar(value=False)
        ctk.CTkCheckBox(form_frame, text="Remember me on this computer", variable=self.remember_var,
                        font=Theme.small_font(), text_color=Theme.TEXT_MUTED,
                        fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER).pack(anchor="w", pady=(0, 16))

        ctk.CTkButton(card, text="🔑 Sign In", font=Theme.subtitle_font(),
                      fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER,
                      corner_radius=18, height=44, command=self._handle_login).pack(fill="x", padx=38, pady=(0, 10))

        ctk.CTkButton(card, text="⚡ Fill Demo Account (alex / password123)", font=Theme.small_font(),
                      fg_color=Theme.DARK_CARD, hover_color=Theme.DARK_CARD_HOVER,
                      text_color=Theme.SECONDARY, corner_radius=12, height=34,
                      command=self._fill_demo).pack(fill="x", padx=38, pady=(0, 14))

        ctk.CTkButton(card, text="Don't have an account? Create Account", font=Theme.small_font(),
                      fg_color="transparent", text_color=Theme.PRIMARY_LIGHT,
                      command=lambda: self.controller.show_page("register")).pack(pady=(0, 4))

        ctk.CTkButton(card, text="New to PyMaster AI? Take Welcome Tour", font=Theme.small_font(),
                      fg_color="transparent", text_color=Theme.TEXT_MUTED,
                      command=lambda: self.controller.show_page("welcome")).pack(pady=(0, 16))

    def _toggle_password(self):
        self.show_password = not self.show_password
        self.pass_entry.configure(show="" if self.show_password else "•")
        self.toggle_pass_btn.configure(text="🔒" if self.show_password else "👁")

    def _fill_demo(self):
        self.user_entry.delete(0, "end")
        self.user_entry.insert(0, "alex")
        self.pass_entry.delete(0, "end")
        self.pass_entry.insert(0, "password123")
        self.status_lbl.configure(text="Demo credentials filled. Click Sign In.", text_color=Theme.SECONDARY)

    def _handle_login(self):
        user_input = self.user_entry.get().strip()
        password   = self.pass_entry.get().strip()
        remember   = self.remember_var.get()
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


# ─────────────────────────────────────────────
# REGISTER PAGE
# ─────────────────────────────────────────────
class RegisterPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self._build_ui()

    def _build_ui(self):
        card = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=24,
                            border_width=1, border_color=Theme.BORDER_COLOR)
        card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.48, relheight=0.88)

        ctk.CTkLabel(card, text="Create Your PyMaster Account", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(pady=(25, 5))
        ctk.CTkLabel(card, text="Join thousands of developers learning Python 3.13", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(pady=(0, 15))

        self.status_lbl = ctk.CTkLabel(card, text="", font=Theme.small_font(), text_color=Theme.ERROR)
        self.status_lbl.pack(pady=(0, 10))

        form_frame = ctk.CTkScrollableFrame(card, fg_color="transparent", corner_radius=0)
        form_frame.pack(fill="both", expand=True, padx=30, pady=(0, 15))

        fields = [
            ("Full Name",    "name_entry",  "e.g. Alex Mercer",       False, None),
            ("Username",     "user_entry",  "e.g. alex_coder",        False, None),
            ("Email Address","email_entry", "e.g. alex@example.com",  False, None),
            ("Password",     "pass_entry",  "••••••••",               True,  None),
            ("Date of Birth","dob_entry",   "YYYY-MM-DD",             False, "2002-05-15"),
        ]
        for label, attr, placeholder, is_pass, default in fields:
            ctk.CTkLabel(form_frame, text=label, font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(5, 2))
            entry = ctk.CTkEntry(form_frame, placeholder_text=placeholder, height=38,
                                 fg_color=Theme.DARK_CARD, border_width=1, border_color=Theme.BORDER_COLOR,
                                 show="•" if is_pass else "")
            if default:
                entry.insert(0, default)
            entry.pack(fill="x", pady=(0, 10))
            setattr(self, attr, entry)

        ctk.CTkLabel(form_frame, text="Learning Level Track", font=Theme.small_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(5, 2))
        selected_lvl = getattr(self.controller, "selected_level", "Beginner")
        self.level_combo = ctk.CTkOptionMenu(form_frame, values=["Beginner", "Intermediate", "Advanced"],
                                             height=38, fg_color=Theme.DARK_CARD, button_color=Theme.PRIMARY)
        self.level_combo.set(selected_lvl)
        self.level_combo.pack(fill="x", pady=(0, 15))

        ctk.CTkButton(card, text="✨ Create Account & Start Learning", font=Theme.subtitle_font(),
                      fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER,
                      corner_radius=18, height=42, command=self._handle_register).pack(fill="x", padx=30, pady=(0, 10))

        ctk.CTkButton(card, text="Already have an account? Log In here", font=Theme.small_font(),
                      fg_color="transparent", text_color=Theme.PRIMARY_LIGHT,
                      command=lambda: self.controller.show_page("login")).pack(pady=(0, 20))

    def _handle_register(self):
        name     = self.name_entry.get().strip()
        username = self.user_entry.get().strip()
        email    = self.email_entry.get().strip()
        password = self.pass_entry.get().strip()
        dob      = self.dob_entry.get().strip()
        level    = self.level_combo.get()
        if not name or not username or not email or not password:
            self.status_lbl.configure(text="❌ Please fill in all required fields.", text_color=Theme.ERROR)
            return
        db = getattr(self.controller, "db", None)
        if db:
            success, msg, user = db.register_user(name, username, email, password, dob, level)
            if success:
                self.status_lbl.configure(text="✅ " + msg, text_color=Theme.SUCCESS)
                self.controller.on_login_success(user)
            else:
                self.status_lbl.configure(text="❌ " + msg, text_color=Theme.ERROR)
