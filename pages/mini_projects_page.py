"""
Mini Projects catalog page featuring guided real-world projects unlocked by chapter completion.
"""

import customtkinter as ctk
from utils.theme import Theme
from components.code_runner import CodeRunner

MINI_PROJECTS = [
    {
        "id": "mp1",
        "title": "Calculator CLI App",
        "unlocked_by": "Chapter 7: Functions",
        "desc": "Build an interactive arithmetic calculator CLI application supporting basic operators.",
        "starter": "def calculator():\n    a = 15\n    b = 3\n    print(f'Add: {a+b}')\n    print(f'Sub: {a-b}')\n    print(f'Mul: {a*b}')\n    print(f'Div: {a/b}')\n\ncalculator()"
    },
    {
        "id": "mp2",
        "title": "Interactive Todo List Manager",
        "unlocked_by": "Chapter 8: Lists",
        "desc": "Create a task list manager to add, complete, and display pending study tasks.",
        "starter": "todos = []\ndef add_task(t): todos.append(t)\ndef show_tasks(): print('Tasks:', todos)\n\nadd_task('Study PyMaster Ch 8')\nadd_task('Solve 3 Coding Problems')\nshow_tasks()"
    },
    {
        "id": "mp3",
        "title": "File Log Parser & Formatter",
        "unlocked_by": "Chapter 12: File Handling",
        "desc": "Parse log entry lines and extract timestamped error alerts.",
        "starter": "log_data = '[10:00:01] INFO Login\\n[10:02:14] ERROR DB Timeout'\nfor line in log_data.split('\\n'):\n    if 'ERROR' in line:\n        print('ALERT:', line)"
    },
    {
        "id": "mp4",
        "title": "Bank Account OOP Engine",
        "unlocked_by": "Chapter 14: OOP",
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

        ctk.CTkLabel(header, text="🚀 Mini Projects Hub", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(header, text="Build real-world Python applications to solidify your software engineering portfolio.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 0))

        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)

        for proj in MINI_PROJECTS:
            card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_SURFACE, corner_radius=16, border_width=1, border_color=Theme.BORDER_COLOR)
            card.pack(fill="x", pady=10)

            card_inner = ctk.CTkFrame(card, fg_color="transparent")
            card_inner.pack(fill="both", expand=True, padx=20, pady=20)

            c_top = ctk.CTkFrame(card_inner, fg_color="transparent")
            c_top.pack(fill="x", pady=(0, 6))

            ctk.CTkLabel(c_top, text=f"🚀 {proj['title']}", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(side="left")
            ctk.CTkLabel(c_top, text=proj["unlocked_by"], font=Theme.small_font(), text_color=Theme.SECONDARY, fg_color="#0F2630", corner_radius=8, padx=8, pady=2).pack(side="right")

            ctk.CTkLabel(card_inner, text=proj["desc"], font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(0, 10))

            editor = ctk.CTkTextbox(card_inner, font=("Consolas", 12), fg_color="#12121A", text_color="#F8FAFC", height=100, corner_radius=10, border_width=1, border_color=Theme.BORDER_COLOR)
            editor.pack(fill="x", pady=(0, 10))
            editor.insert("1.0", proj["starter"])

            out_lbl = ctk.CTkLabel(card_inner, text="", font=Theme.small_font(), text_color=Theme.SUCCESS, justify="left")
            out_lbl.pack(anchor="w", pady=(2, 5))

            def _test_proj(ed=editor, lbl=out_lbl):
                lbl.configure(text="⏳ Executing...")
                CodeRunner.run_code_async(ed.get("1.0", "end-1c"), lambda succ, out, t: lbl.configure(text=f"Console Output:\n{out}"))

            run_btn = ctk.CTkButton(
                card_inner, 
                text="▶ Test Mini Project Code", 
                fg_color=Theme.PRIMARY, 
                hover_color=Theme.PRIMARY_HOVER, 
                corner_radius=12,
                height=36, 
                width=170, 
                command=_test_proj
            )
            run_btn.pack(anchor="w")

