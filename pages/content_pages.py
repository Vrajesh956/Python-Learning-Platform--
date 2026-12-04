"""
Merged simple content pages:
  NotesPage, FlashcardsPage, MiniProjectsPage, BadgesPage
"""

import customtkinter as ctk
from utils.theme import Theme
from utils.curriculum_data import CHAPTERS
from utils.helpers import evaluate_badges
from components.rich_notes_view import RichNotesView
from components.flashcard_widget import FlashcardWidget
from components.code_runner import CodeRunner


# ─────────────────────────────────────────────
# NOTES PAGE
# ─────────────────────────────────────────────
class NotesPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self._build_ui()

    def _build_ui(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(20, 10))
        ctk.CTkLabel(header, text="📝 Python Short Notes & Reference Cards",
                     font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(header, text="Clean, formatted reference cards with syntax summaries, key rules, and copyable code.",
                     font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 0))

        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)

        for chap in CHAPTERS:
            card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_SURFACE, corner_radius=16,
                                border_width=1, border_color=Theme.BORDER_COLOR)
            card.pack(fill="x", pady=10)

            c_inner = ctk.CTkFrame(card, fg_color="transparent")
            c_inner.pack(fill="both", expand=True, padx=18, pady=16)

            c_top = ctk.CTkFrame(c_inner, fg_color="transparent")
            c_top.pack(fill="x", pady=(0, 8))

            ctk.CTkLabel(c_top, text=f"{chap['icon']} Chapter {chap['id']}: {chap['title']}",
                         font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(side="left")

            ctk.CTkButton(c_top, text="Open Chapter ▶", width=120, height=30,
                          fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER,
                          corner_radius=10, font=Theme.get_font(11, "bold"),
                          command=lambda cid=chap['id']: self.controller.open_chapter(cid)).pack(side="right")

            RichNotesView(c_inner, notes_text=chap["notes"], height=220).pack(fill="x", pady=(4, 0))


# ─────────────────────────────────────────────
# FLASHCARDS PAGE
# ─────────────────────────────────────────────
class FlashcardsPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self.current_idx = 0

        self.all_cards = []
        for chap in CHAPTERS:
            for fc in chap.get("flashcards", []):
                self.all_cards.append(fc)

        self._build_ui()

    def _build_ui(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(20, 10))
        ctk.CTkLabel(header, text="🎴 Interactive Flashcard Deck",
                     font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(header, text="Flip cards to test your memory and retain key Python syntax & rules.",
                     font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 0))

        if not self.all_cards:
            ctk.CTkLabel(self, text="No flashcards loaded.", font=Theme.subtitle_font()).pack(pady=50)
            return

        self.card_container = ctk.CTkFrame(self, fg_color="transparent")
        self.card_container.pack(expand=True, fill="both", padx=80, pady=20)
        self._render_current_card()

        ctrl = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, height=60, corner_radius=16)
        ctrl.pack(fill="x", padx=80, pady=(0, 25))

        ctk.CTkButton(ctrl, text="◀ Previous", width=120, height=36,
                      fg_color=Theme.DARK_CARD, command=self._prev_card).pack(side="left", padx=20, pady=12)

        self.counter_lbl = ctk.CTkLabel(ctrl, text=f"Card 1 of {len(self.all_cards)}",
                                        font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN)
        self.counter_lbl.pack(side="left", expand=True)

        ctk.CTkButton(ctrl, text="Next ▶", width=120, height=36,
                      fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER,
                      command=self._next_card).pack(side="right", padx=20, pady=12)

    def _render_current_card(self):
        for child in self.card_container.winfo_children():
            child.destroy()
        card_info = self.all_cards[self.current_idx]
        db   = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        bm_list = db.get_user_bookmarks(user.get("id", 1), "flashcard") if db else []
        is_bm = card_info["id"] in bm_list

        def _on_bm_toggle(cid, is_bookmarked):
            if db and user:
                db.toggle_bookmark(user.get("id", 1), "flashcard", cid)

        FlashcardWidget(self.card_container, card_id=card_info["id"], title=card_info["title"],
                        front_text=card_info["front"], back_text=card_info["back"],
                        code_example=card_info.get("code", ""), category=card_info.get("category", "Basics"),
                        is_bookmarked=is_bm, on_bookmark_toggle=_on_bm_toggle).pack(expand=True, fill="both")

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


# ─────────────────────────────────────────────
# MINI PROJECTS PAGE
# ─────────────────────────────────────────────
_MINI_PROJECTS = [
    {
        "id": "mp1", "title": "Calculator CLI App", "unlocked_by": "Chapter 7: Functions",
        "desc": "Build an interactive arithmetic calculator CLI application supporting basic operators.",
        "starter": "def calculator():\n    a = 15\n    b = 3\n    print(f'Add: {a+b}')\n    print(f'Sub: {a-b}')\n    print(f'Mul: {a*b}')\n    print(f'Div: {a/b}')\n\ncalculator()"
    },
    {
        "id": "mp2", "title": "Interactive Todo List Manager", "unlocked_by": "Chapter 8: Lists",
        "desc": "Create a task list manager to add, complete, and display pending study tasks.",
        "starter": "todos = []\ndef add_task(t): todos.append(t)\ndef show_tasks(): print('Tasks:', todos)\n\nadd_task('Study PyMaster Ch 8')\nadd_task('Solve 3 Coding Problems')\nshow_tasks()"
    },
    {
        "id": "mp3", "title": "File Log Parser & Formatter", "unlocked_by": "Chapter 12: File Handling",
        "desc": "Parse log entry lines and extract timestamped error alerts.",
        "starter": "log_data = '[10:00:01] INFO Login\\n[10:02:14] ERROR DB Timeout'\nfor line in log_data.split('\\n'):\n    if 'ERROR' in line:\n        print('ALERT:', line)"
    },
    {
        "id": "mp4", "title": "Bank Account OOP Engine", "unlocked_by": "Chapter 14: OOP",
        "desc": "Design a BankAccount class with deposit, withdraw, and balance statement methods.",
        "starter": "class BankAccount:\n    def __init__(self, owner, balance=500):\n        self.owner = owner\n        self.balance = balance\n    def deposit(self, amt):\n        self.balance += amt\n        print(f'Deposited ${amt}. New Balance: ${self.balance}')\n\nacc = BankAccount('Alex')\nacc.deposit(150)"
    }
]

class MiniProjectsPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self._build_ui()

    def _build_ui(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(20, 10))
        ctk.CTkLabel(header, text="🚀 Mini Projects Hub",
                     font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(header, text="Build real-world Python applications to solidify your software engineering portfolio.",
                     font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 0))

        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)

        for proj in _MINI_PROJECTS:
            card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_SURFACE, corner_radius=16,
                                border_width=1, border_color=Theme.BORDER_COLOR)
            card.pack(fill="x", pady=10)

            card_inner = ctk.CTkFrame(card, fg_color="transparent")
            card_inner.pack(fill="both", expand=True, padx=20, pady=20)

            c_top = ctk.CTkFrame(card_inner, fg_color="transparent")
            c_top.pack(fill="x", pady=(0, 6))
            ctk.CTkLabel(c_top, text=f"🚀 {proj['title']}", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(side="left")
            ctk.CTkLabel(c_top, text=proj["unlocked_by"], font=Theme.small_font(), text_color=Theme.SECONDARY,
                         fg_color="#0F2630", corner_radius=8, padx=8, pady=2).pack(side="right")

            ctk.CTkLabel(card_inner, text=proj["desc"], font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(0, 10))

            editor = ctk.CTkTextbox(card_inner, font=("Consolas", 12), fg_color="#12121A", text_color="#F8FAFC",
                                    height=100, corner_radius=10, border_width=1, border_color=Theme.BORDER_COLOR)
            editor.pack(fill="x", pady=(0, 8))
            editor.insert("1.0", proj["starter"])

            ctk.CTkLabel(card_inner, text="Console Output:", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w")

            out_box = ctk.CTkTextbox(card_inner, font=("Consolas", 11), fg_color="#0D0D1A", text_color=Theme.SUCCESS,
                                     height=70, corner_radius=8)
            out_box.pack(fill="x", pady=(2, 8))
            out_box.insert("1.0", "Click ▶ Test Mini Project Code to see output here.")
            out_box.configure(state="disabled")

            run_btn = ctk.CTkButton(card_inner, text="▶ Test Mini Project Code",
                                    fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER,
                                    corner_radius=12, height=36, width=200)
            run_btn.pack(anchor="w")

            def _test_proj(ed=editor, ob=out_box, btn=run_btn):
                btn.configure(state="disabled", text="⏳ Running...")
                ob.configure(state="normal")
                ob.delete("1.0", "end")
                ob.insert("1.0", "⏳ Executing...")
                ob.configure(state="disabled")

                def _cb(succ, out, elapsed):
                    def _update():
                        ob.configure(state="normal")
                        ob.delete("1.0", "end")
                        prefix = "✅" if succ else "❌"
                        ob.insert("1.0", f"{prefix} [{elapsed:.3f}s]\n{out}")
                        ob.configure(state="disabled")
                        btn.configure(state="normal", text="▶ Test Mini Project Code")
                    self.after(0, _update)

                CodeRunner.run_code_async(ed.get("1.0", "end-1c"), _cb)

            run_btn.configure(command=_test_proj)


# ─────────────────────────────────────────────
# BADGES PAGE
# ─────────────────────────────────────────────
class BadgesPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self._build_ui()

    def _build_ui(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(20, 10))
        ctk.CTkLabel(header, text="🏆 Developer Badges & Achievement Showcase",
                     font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(header, text="Earn badges across Bronze, Silver, Gold, and Diamond tiers as you learn.",
                     font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 0))

        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)
        scroll.columnconfigure((0, 1, 2), weight=1)

        db      = getattr(self.controller, "db", None)
        user    = getattr(self.controller, "current_user", None) or {}
        user_id = user.get("id", 1)
        xp      = user.get("xp", 350)
        streak  = user.get("daily_streak", 3)

        all_chaps     = db.get_all_chapters_progress(user_id) if db else {}
        completed_cnt = sum(1 for c in all_chaps.values() if c.get("status") == "completed")
        badges_data   = evaluate_badges(xp, completed_cnt, 3, streak)

        for idx, b in enumerate(badges_data):
            r, c_col    = idx // 3, idx % 3
            unlocked    = b["unlocked"]
            tier_color  = b["color"]

            card = ctk.CTkFrame(scroll,
                                fg_color=Theme.DARK_SURFACE if unlocked else "#141420",
                                corner_radius=16, border_width=1,
                                border_color=tier_color if unlocked else Theme.BORDER_COLOR)
            card.grid(row=r, column=c_col, padx=8, pady=8, sticky="nsew")

            card_inner = ctk.CTkFrame(card, fg_color="transparent")
            card_inner.pack(fill="both", expand=True, padx=16, pady=16)

            card_top = ctk.CTkFrame(card_inner, fg_color="transparent")
            card_top.pack(fill="x", pady=(0, 5))
            ctk.CTkLabel(card_top, text="🎖️", font=("Segoe UI", 32)).pack(side="left")
            ctk.CTkLabel(card_top, text=b["tier"], font=Theme.small_font(), text_color=tier_color,
                         fg_color="#1E1E30", corner_radius=10, padx=8, pady=2).pack(side="right")

            ctk.CTkLabel(card_inner, text=b["title"], font=Theme.subtitle_font(),
                         text_color=Theme.TEXT_MAIN if unlocked else Theme.TEXT_MUTED).pack(anchor="w", pady=(5, 2))
            ctk.CTkLabel(card_inner, text=b["desc"], font=Theme.small_font(), text_color=Theme.TEXT_MUTED,
                         wraplength=220, justify="left").pack(anchor="w", pady=(0, 10))

            stars_str = "★" * b["stars"] + "☆" * (5 - b["stars"])
            ctk.CTkLabel(card_inner, text=f"Rating: {stars_str}", font=("Segoe UI", 12, "bold"),
                         text_color=Theme.ACCENT_GOLD if unlocked else Theme.TEXT_MUTED).pack(anchor="w", pady=(0, 8))

            status_text  = "Unlocked ✅" if unlocked else "Locked 🔒"
            ctk.CTkLabel(card_inner, text=status_text, font=Theme.small_font(),
                         text_color=Theme.SUCCESS if unlocked else Theme.TEXT_MUTED,
                         fg_color="#122A20" if unlocked else "#1E1E2C",
                         corner_radius=8, padx=8, pady=2).pack(anchor="w")
