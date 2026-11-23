"""
Short Notes Page featuring filterable concept cards with code snippets, syntax summaries, and quick copy.
"""

import customtkinter as ctk
from utils.theme import Theme
from utils.curriculum_data import CHAPTERS
from components.rich_notes_view import RichNotesView

class NotesPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        self._build_ui()

    def _build_ui(self):
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(20, 10))

        ctk.CTkLabel(header, text="📝 Python Short Notes & Reference Cards", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(header, text="Clean, formatted reference cards with syntax summaries, key rules, and copyable code.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 0))

        # Main Scroll Area
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)

        for chap in CHAPTERS:
            card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_SURFACE, corner_radius=16, border_width=1, border_color=Theme.BORDER_COLOR)
            card.pack(fill="x", pady=10)

            c_inner = ctk.CTkFrame(card, fg_color="transparent")
            c_inner.pack(fill="both", expand=True, padx=18, pady=16)

            c_top = ctk.CTkFrame(c_inner, fg_color="transparent")
            c_top.pack(fill="x", pady=(0, 8))

            ctk.CTkLabel(c_top, text=f"{chap['icon']} Chapter {chap['id']}: {chap['title']}", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(side="left")
            
            read_btn = ctk.CTkButton(
                c_top, 
                text="Open Chapter ▶", 
                width=120, 
                height=30, 
                fg_color=Theme.PRIMARY, 
                hover_color=Theme.PRIMARY_HOVER,
                corner_radius=10,
                font=Theme.get_font(11, "bold"),
                command=lambda cid=chap['id']: self.controller.open_chapter(cid)
            )
            read_btn.pack(side="right")

            # Render Rich Notes Container Box
            rich_view = RichNotesView(c_inner, notes_text=chap["notes"], height=220)
            rich_view.pack(fill="x", pady=(4, 0))

