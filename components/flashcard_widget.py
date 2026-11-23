"""
Interactive 3D-style Flashcard widget with flip state, bookmarking, and code copy capabilities.
"""

import customtkinter as ctk
from utils.theme import Theme

class FlashcardWidget(ctk.CTkFrame):
    def __init__(self, parent, card_id="1", title="Variables", front_text="What is a Variable in Python?", back_text="A variable is a named location in memory used to store data.", code_example="x = 10\nname = 'PyMaster'", category="Basics", is_bookmarked=False, on_bookmark_toggle=None, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_CARD, corner_radius=16, border_width=1, border_color=Theme.BORDER_COLOR, **kwargs)
        self.card_id = card_id
        self.title = title
        self.front_text = front_text
        self.back_text = back_text
        self.code_example = code_example
        self.category = category
        self.is_bookmarked = is_bookmarked
        self.on_bookmark_toggle = on_bookmark_toggle
        self.is_flipped = False

        self.pack_propagate(False)
        self._build_ui()

    def _build_ui(self):
        # Clear frame
        for child in self.winfo_children():
            child.destroy()

        # 1. Top Bar (Category tag + Bookmark button)
        top_bar = ctk.CTkFrame(self, fg_color="transparent")
        top_bar.pack(side="top", fill="x", padx=15, pady=(10, 5))

        cat_lbl = ctk.CTkLabel(
            top_bar, 
            text=f"🏷️ {self.category.upper()}", 
            font=Theme.small_font(), 
            text_color=Theme.PRIMARY_LIGHT, 
            fg_color="#2A2352", 
            corner_radius=10,
            padx=8,
            pady=2
        )
        cat_lbl.pack(side="left")

        star_symbol = "★" if self.is_bookmarked else "☆"
        star_color = Theme.ACCENT_GOLD if self.is_bookmarked else Theme.TEXT_MUTED
        self.bm_btn = ctk.CTkButton(
            top_bar, 
            text=star_symbol, 
            width=28, 
            height=28, 
            fg_color="transparent", 
            text_color=star_color, 
            font=("Segoe UI", 16),
            command=self._toggle_bookmark
        )
        self.bm_btn.pack(side="right")

        # 2. Bottom Flip Control Button (pinned at bottom)
        flip_btn = ctk.CTkButton(
            self, 
            text="🔄 Flip to Answer" if not self.is_flipped else "↩️ Show Question", 
            font=Theme.get_font(11, "bold"),
            fg_color=Theme.PRIMARY if not self.is_flipped else Theme.DARK_SURFACE, 
            hover_color=Theme.PRIMARY_HOVER,
            corner_radius=12,
            height=32,
            command=self._flip
        )
        flip_btn.pack(side="bottom", fill="x", padx=15, pady=(0, 10))

        # 3. Main Body content (Front vs Back) fills middle
        self.body_frame = ctk.CTkFrame(self, fg_color="transparent", cursor="hand2")
        self.body_frame.pack(side="top", fill="both", expand=True, padx=15, pady=5)
        self.body_frame.bind("<Button-1>", lambda e: self._flip())

        if not self.is_flipped:
            # Front Side (Question)
            icon_lbl = ctk.CTkLabel(self.body_frame, text="💡", font=("Segoe UI", 32), cursor="hand2")
            icon_lbl.pack(pady=(5, 2))
            icon_lbl.bind("<Button-1>", lambda e: self._flip())

            title_lbl = ctk.CTkLabel(self.body_frame, text=self.title, font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN, cursor="hand2")
            title_lbl.pack(pady=2)
            title_lbl.bind("<Button-1>", lambda e: self._flip())

            q_lbl = ctk.CTkLabel(self.body_frame, text=self.front_text, font=Theme.body_font(), text_color=Theme.TEXT_MUTED, wraplength=280, cursor="hand2")
            q_lbl.pack(pady=5)
            q_lbl.bind("<Button-1>", lambda e: self._flip())

            flip_hint = ctk.CTkLabel(self.body_frame, text="✨ Click card to flip and view Answer", font=Theme.small_font(), text_color=Theme.SECONDARY, cursor="hand2")
            flip_hint.pack(side="bottom", pady=2)
            flip_hint.bind("<Button-1>", lambda e: self._flip())
        else:
            # Back Side (Answer)
            header_ans = ctk.CTkLabel(self.body_frame, text="✅ Answer:", font=Theme.subtitle_font(), text_color=Theme.SUCCESS, cursor="hand2")
            header_ans.pack(anchor="w", pady=(0, 2))
            header_ans.bind("<Button-1>", lambda e: self._flip())

            ans_lbl = ctk.CTkLabel(self.body_frame, text=self.back_text, font=Theme.body_font(), text_color=Theme.TEXT_MAIN, wraplength=280, justify="left", cursor="hand2")
            ans_lbl.pack(anchor="w", pady=(0, 5))
            ans_lbl.bind("<Button-1>", lambda e: self._flip())

            if self.code_example:
                code_box = ctk.CTkTextbox(self.body_frame, font=("Consolas", 10), fg_color="#181824", text_color="#A29BFE", height=70, corner_radius=8)
                code_box.pack(fill="x", pady=2)
                code_box.insert("1.0", self.code_example)
                code_box.configure(state="disabled")

    def _flip(self):
        self.is_flipped = not self.is_flipped
        self._build_ui()

    def _toggle_bookmark(self):
        self.is_bookmarked = not self.is_bookmarked
        star_symbol = "★" if self.is_bookmarked else "☆"
        star_color = Theme.ACCENT_GOLD if self.is_bookmarked else Theme.TEXT_MUTED
        self.bm_btn.configure(text=star_symbol, text_color=star_color)
        if self.on_bookmark_toggle:
            self.on_bookmark_toggle(self.card_id, self.is_bookmarked)
