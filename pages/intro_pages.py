"""
3-Step Introduction Pages carousel introducing key platform capabilities (Learn Python, Practice Coding, AI Assistant).
"""

import customtkinter as ctk
from utils.theme import Theme

SLIDES = [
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
        # Center Card Container
        self.card = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=24, border_width=1, border_color=Theme.BORDER_COLOR)
        self.card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.75, relheight=0.75)

        # Top Step indicator
        self.step_label = ctk.CTkLabel(self.card, text="Step 1 of 3", font=Theme.small_font(), text_color=Theme.SECONDARY)
        self.step_label.pack(pady=(30, 5))

        # Main Icon
        self.icon_label = ctk.CTkLabel(self.card, text="", font=("Segoe UI", 72))
        self.icon_label.pack(pady=10)

        # Title & Subtitle
        self.title_label = ctk.CTkLabel(self.card, text="", font=(Theme.FONT_FAMILY, 26, "bold"), text_color=Theme.TEXT_MAIN)
        self.title_label.pack(pady=5)

        self.sub_label = ctk.CTkLabel(self.card, text="", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT)
        self.sub_label.pack(pady=(0, 15))

        # Description
        self.desc_label = ctk.CTkLabel(self.card, text="", font=Theme.body_font(), text_color=Theme.TEXT_MUTED, wraplength=480, justify="center")
        self.desc_label.pack(pady=(0, 20))

        # Indicator Dots
        self.dots_frame = ctk.CTkFrame(self.card, fg_color="transparent")
        self.dots_frame.pack(pady=10)
        self.dots = []
        for i in range(3):
            dot = ctk.CTkLabel(self.dots_frame, text="●", font=("Segoe UI", 16), text_color=Theme.PRIMARY if i==0 else Theme.DARK_CARD)
            dot.pack(side="left", padx=4)
            self.dots.append(dot)

        # Navigation Footer Buttons
        footer = ctk.CTkFrame(self.card, fg_color="transparent")
        footer.pack(side="bottom", fill="x", padx=40, pady=30)

        self.prev_btn = ctk.CTkButton(
            footer, 
            text="◀ Previous", 
            width=110, 
            fg_color=Theme.DARK_CARD, 
            hover_color=Theme.DARK_CARD_HOVER,
            command=self._prev_slide
        )
        self.prev_btn.pack(side="left")

        self.skip_btn = ctk.CTkButton(
            footer, 
            text="Skip to Level Select", 
            width=140, 
            fg_color="transparent", 
            text_color=Theme.TEXT_MUTED,
            command=lambda: self.controller.show_page("level_select")
        )
        self.skip_btn.pack(side="left", expand=True)

        self.next_btn = ctk.CTkButton(
            footer, 
            text="Next ▶", 
            width=140, 
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER,
            command=self._next_slide
        )
        self.next_btn.pack(side="right")

        self._render_slide()

    def _render_slide(self):
        data = SLIDES[self.current_step]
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
