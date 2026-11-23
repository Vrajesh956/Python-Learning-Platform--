"""
Welcome screen introducing PyMaster AI desktop application with hero banner and call-to-action buttons.
"""

import customtkinter as ctk
from utils.theme import Theme

class WelcomePage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        self._build_ui()

    def _build_ui(self):
        # Hero Container Card
        card = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=24, border_width=1, border_color=Theme.BORDER_COLOR)
        card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.85, relheight=0.85)

        # Header Badge
        badge = ctk.CTkLabel(
            card, 
            text="✨ WELCOME TO THE FUTURE OF PYTHON LEARNING", 
            font=Theme.get_font(11, "bold"), 
            text_color=Theme.SECONDARY, 
            fg_color="#19383A", 
            corner_radius=12,
            padx=12,
            pady=4
        )
        badge.pack(pady=(40, 15))

        # Main Title
        title = ctk.CTkLabel(
            card, 
            text="Master Python 3.13 & AI Development\nwith PyMaster AI", 
            font=(Theme.FONT_FAMILY, 32, "bold"), 
            text_color=Theme.TEXT_MAIN,
            justify="center"
        )
        title.pack(pady=(0, 15))

        # Description
        desc = ctk.CTkLabel(
            card, 
            text="An all-in-one desktop learning ecosystem featuring 16 interactive chapters, embedded VLC video lessons,\nbuilt-in Python IDE, ChatGPT AI coding assistant, MCQ quizzes, coding practice, and certified badges.", 
            font=Theme.body_font(), 
            text_color=Theme.TEXT_MUTED,
            justify="center"
        )
        desc.pack(pady=(0, 30))

        # Features grid cards
        features_frame = ctk.CTkFrame(card, fg_color="transparent")
        features_frame.pack(fill="x", padx=60, pady=(0, 40))
        features_frame.columnconfigure((0, 1, 2), weight=1)

        feats = [
            ("📚 Interactive Curriculum", "16 structured chapters covering Basics to OOP & Libraries."),
            ("🤖 AI Tutor & Debugger", "Instant code line explanations and automated bug detection."),
            ("🏆 Certifications & Badges", "Earn XP, unlock badges, and generate official PDF certificates.")
        ]

        for i, (f_title, f_desc) in enumerate(feats):
            f_card = ctk.CTkFrame(features_frame, fg_color=Theme.DARK_CARD, corner_radius=16)
            f_card.grid(row=0, column=i, padx=10, sticky="ew")

            ctk.CTkLabel(f_card, text=f_title, font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(anchor="w", pady=(0, 5))
            ctk.CTkLabel(f_card, text=f_desc, font=Theme.small_font(), text_color=Theme.TEXT_MUTED, wraplength=200, justify="left").pack(anchor="w")

        # Action Buttons
        btn_frame = ctk.CTkFrame(card, fg_color="transparent")
        btn_frame.pack(pady=(0, 30))

        start_btn = ctk.CTkButton(
            btn_frame, 
            text="🚀 Get Started (Introduction)", 
            font=Theme.subtitle_font(), 
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER,
            corner_radius=20,
            height=45,
            width=240,
            command=lambda: self.controller.show_page("intro")
        )
        start_btn.pack(side="left", padx=10)

        login_btn = ctk.CTkButton(
            btn_frame, 
            text="🔑 Already Have an Account? Login", 
            font=Theme.subtitle_font(), 
            fg_color=Theme.DARK_CARD, 
            hover_color=Theme.DARK_CARD_HOVER,
            corner_radius=20,
            height=45,
            width=260,
            command=lambda: self.controller.show_page("login")
        )
        login_btn.pack(side="left", padx=10)
