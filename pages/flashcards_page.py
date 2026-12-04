"""
Standalone Flashcards Page featuring interactive flip cards, bookmarking, and deck navigation.
"""

import customtkinter as ctk
from utils.theme import Theme
from utils.curriculum_data import CHAPTERS
from components.flashcard_widget import FlashcardWidget

class FlashcardsPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self.current_idx = 0

        # Collect all flashcards across chapters
        self.all_cards = []
        for chap in CHAPTERS:
            for fc in chap.get("flashcards", []):
                self.all_cards.append(fc)

        self._build_ui()

    def _build_ui(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(20, 10))

        ctk.CTkLabel(header, text="🎴 Interactive Flashcard Deck", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(header, text="Flip cards to test your memory and retain key Python syntax & rules.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 0))

        if not self.all_cards:
            ctk.CTkLabel(self, text="No flashcards loaded.", font=Theme.subtitle_font()).pack(pady=50)
            return

        # Main Flashcard View Container
        self.card_container = ctk.CTkFrame(self, fg_color="transparent")
        self.card_container.pack(expand=True, fill="both", padx=80, pady=20)

        self._render_current_card()

        # Bottom Deck Controls
        ctrl = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, height=60, corner_radius=16)
        ctrl.pack(fill="x", padx=80, pady=(0, 25))

        prev_btn = ctk.CTkButton(ctrl, text="◀ Previous", width=120, height=36, fg_color=Theme.DARK_CARD, command=self._prev_card)
        prev_btn.pack(side="left", padx=20, pady=12)

        self.counter_lbl = ctk.CTkLabel(ctrl, text=f"Card 1 of {len(self.all_cards)}", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN)
        self.counter_lbl.pack(side="left", expand=True)

        next_btn = ctk.CTkButton(ctrl, text="Next ▶", width=120, height=36, fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER, command=self._next_card)
        next_btn.pack(side="right", padx=20, pady=12)

    def _render_current_card(self):
        for child in self.card_container.winfo_children():
            child.destroy()

        card_info = self.all_cards[self.current_idx]
        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}

        bm_list = db.get_user_bookmarks(user.get("id", 1), "flashcard") if db else []
        is_bm = card_info["id"] in bm_list

        def _on_bm_toggle(cid, is_bookmarked):
            if db and user:
                db.toggle_bookmark(user.get("id", 1), "flashcard", cid)

        fc = FlashcardWidget(
            self.card_container,
            card_id=card_info["id"],
            title=card_info["title"],
            front_text=card_info["front"],
            back_text=card_info["back"],
            code_example=card_info.get("code", ""),
            category=card_info.get("category", "Basics"),
            is_bookmarked=is_bm,
            on_bookmark_toggle=_on_bm_toggle
        )
        fc.pack(expand=True, fill="both")

    def _next_card(self):
        if self.current_idx < len(self.all_cards) - 1:
            self.current_idx += 1
            self.counter_lbl.configure(text=f"Card {self.current_idx + 1} of {len(self.all_cards)}")
            self._render_current_card()

    def _prev_card(self):
        if self.current_idx > 0:
            self.current_idx -= 1
            self.counter_lbl.configure(text=f"Card {self.current_idx + 1} of {len(self.all_cards)}")
            self._render_current_card()
