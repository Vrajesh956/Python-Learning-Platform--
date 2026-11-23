"""
Choose Learning Level page allowing selection of Beginner, Intermediate, or Advanced track.
"""

import customtkinter as ctk
from utils.theme import Theme

LEVELS = [
    {
        "id": "Beginner",
        "icon": "🌱",
        "name": "Beginner Level",
        "badge": "For New coders",
        "desc": "No prior experience required. Learn fundamental syntax, variables, data types, if conditions, and basic loops step-by-step."
    },
    {
        "id": "Intermediate",
        "icon": "⚡",
        "name": "Intermediate Level",
        "badge": "For Core Learners",
        "desc": "Master functions, list comprehensions, dictionary operations, file handling, exception handling, and Object-Oriented Programming (OOP)."
    },
    {
        "id": "Advanced",
        "icon": "🚀",
        "name": "Advanced Level",
        "badge": "For Experienced Devs",
        "desc": "Build real-world projects, explore NumPy, Pandas, Matplotlib, Web Scraping, Flask, Django, and AI tool integrations."
    }
]

class LevelSelectPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self.selected_level = "Beginner"

        self._build_ui()

    def _build_ui(self):
        # Header
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(pady=(40, 20))

        title = ctk.CTkLabel(header_frame, text="Select Your Python Learning Path", font=(Theme.FONT_FAMILY, 28, "bold"), text_color=Theme.TEXT_MAIN)
        title.pack()

        subtitle = ctk.CTkLabel(header_frame, text="We will customize your daily challenges, quiz difficulty, and recommendation engine accordingly.", font=Theme.subtitle_font(), text_color=Theme.TEXT_MUTED)
        subtitle.pack(pady=5)

        # Cards Container
        cards_container = ctk.CTkFrame(self, fg_color="transparent")
        cards_container.pack(fill="x", padx=60, pady=20)
        cards_container.columnconfigure((0, 1, 2), weight=1)

        self.card_widgets = {}

        for i, lvl in enumerate(LEVELS):
            is_selected = (lvl["id"] == self.selected_level)
            
            card = ctk.CTkFrame(
                cards_container, 
                fg_color=Theme.DARK_SURFACE if is_selected else Theme.DARK_CARD,
                border_width=2 if is_selected else 1,
                border_color=Theme.PRIMARY if is_selected else Theme.BORDER_COLOR,
                corner_radius=18)
            card.grid(row=0, column=i, padx=10, pady=5, sticky="nsew")

            card_inner = ctk.CTkFrame(card, fg_color="transparent")
            card_inner.pack(fill="both", expand=True, padx=20, pady=20)

            icon = ctk.CTkLabel(card_inner, text=lvl["icon"], font=("Segoe UI", 44))
            icon.pack(pady=(0, 10))

            name = ctk.CTkLabel(card_inner, text=lvl["name"], font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN)
            name.pack(pady=2)

            badge = ctk.CTkLabel(card_inner, text=lvl["badge"], font=Theme.small_font(), text_color=Theme.SECONDARY, fg_color="#0F2630", corner_radius=10, padx=8, pady=2)
            badge.pack(pady=(0, 10))

            desc = ctk.CTkLabel(card_inner, text=lvl["desc"], font=Theme.small_font(), text_color=Theme.TEXT_MUTED, wraplength=220, justify="center")
            desc.pack(pady=(0, 18), expand=True)

            select_btn = ctk.CTkButton(
                card_inner, 
                text="Selected ✓" if is_selected else "Select Level", 
                font=Theme.get_font(12, "bold"),
                fg_color=Theme.PRIMARY if is_selected else Theme.DARK_CARD_HOVER,
                hover_color=Theme.PRIMARY_HOVER,
                corner_radius=14,
                height=38,
                command=lambda lid=lvl["id"]: self._select_level(lid)
            )
            select_btn.pack(fill="x")

            self.card_widgets[lvl["id"]] = (card, select_btn)


        # Continue Button
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=30)

        cont_btn = ctk.CTkButton(
            btn_frame, 
            text="Continue to Account Creation ➔", 
            font=Theme.subtitle_font(), 
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER,
            corner_radius=20,
            height=45,
            width=280,
            command=self._on_continue
        )
        cont_btn.pack()

    def _select_level(self, level_id):
        self.selected_level = level_id
        for lid, (card, btn) in self.card_widgets.items():
            is_selected = (lid == level_id)
            card.configure(
                fg_color=Theme.DARK_SURFACE if is_selected else Theme.DARK_CARD,
                border_width=2 if is_selected else 1,
                border_color=Theme.PRIMARY if is_selected else Theme.BORDER_COLOR
            )
            btn.configure(
                text="Selected ✓" if is_selected else "Select Level",
                fg_color=Theme.PRIMARY if is_selected else Theme.DARK_CARD_HOVER
            )

    def _on_continue(self):
        if hasattr(self.controller, "set_selected_level"):
            self.controller.set_selected_level(self.selected_level)
        self.controller.show_page("register")
