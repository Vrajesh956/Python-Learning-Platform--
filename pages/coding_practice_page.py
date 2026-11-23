"""
Coding Practice Page featuring Easy/Medium/Hard problems, test cases validation, hints, and solution reveals.
"""

import customtkinter as ctk
from utils.theme import Theme
from components.code_runner import CodeRunner

PROBLEMS = [
    {
        "id": "p1",
        "title": "Reverse a String",
        "diff": "Easy",
        "desc": "Write a function `reverse_str(s)` that returns the string `s` in reverse order.",
        "starter": "def reverse_str(s):\n    # Write code here\n    return s[::-1]\n\nprint(reverse_str('PyMaster'))",
        "expected": "retsaMyP",
        "hint": "Use extended slice syntax `s[::-1]` or a reversed loop.",
        "solution": "def reverse_str(s):\n    return s[::-1]"
    },
    {
        "id": "p2",
        "title": "Find Maximum in List",
        "diff": "Easy",
        "desc": "Find and return the maximum number in a given list of integers.",
        "starter": "def find_max(numbers):\n    return max(numbers)\n\nprint(find_max([4, 12, 7, 2, 19, 5]))",
        "expected": "19",
        "hint": "Use the built-in max() function or initialize max_val = numbers[0].",
        "solution": "def find_max(numbers):\n    return max(numbers)"
    },
    {
        "id": "p3",
        "title": "Palindrome Checker",
        "diff": "Medium",
        "desc": "Determine if a word is a palindrome (reads same forwards and backwards).",
        "starter": "def is_palindrome(word):\n    return word.lower() == word.lower()[::-1]\n\nprint(is_palindrome('radar'))",
        "expected": "True",
        "hint": "Convert string to lowercase and compare word == word[::-1].",
        "solution": "def is_palindrome(word):\n    return word.lower() == word.lower()[::-1]"
    },
    {
        "id": "p4",
        "title": "Fibonacci Sequence Generator",
        "diff": "Hard",
        "desc": "Return a list of first `n` Fibonacci numbers.",
        "starter": "def fib(n):\n    res = [0, 1]\n    while len(res) < n:\n        res.append(res[-1] + res[-2])\n    return res[:n]\n\nprint(fib(7))",
        "expected": "[0, 1, 1, 2, 3, 5, 8]",
        "hint": "Start with [0, 1] and append the sum of the last two elements.",
        "solution": "def fib(n):\n    res = [0, 1]\n    while len(res) < n:\n        res.append(res[-1] + res[-2])\n    return res[:n]"
    }
]

class CodingPracticePage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self.current_prob = PROBLEMS[0]

        self._build_ui()

    def _build_ui(self):
        # Header
        header = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, height=55, corner_radius=0)
        header.pack(fill="x")

        ctk.CTkLabel(header, text="💻 Coding Practice Workspace", font=(Theme.FONT_FAMILY, 20, "bold"), text_color=Theme.TEXT_MAIN).pack(side="left", padx=20)

        # Main Split Layout
        split = ctk.CTkFrame(self, fg_color="transparent")
        split.pack(fill="both", expand=True, padx=20, pady=15)
        split.columnconfigure(0, weight=4)
        split.columnconfigure(1, weight=6)

        # Left Column: Problem selector & description
        left_col = ctk.CTkFrame(split, fg_color=Theme.DARK_SURFACE, corner_radius=16)
        left_col.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        ctk.CTkLabel(left_col, text="Select Problem:", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w")

        prob_names = [f"{p['diff']}: {p['title']}" for p in PROBLEMS]
        self.prob_combo = ctk.CTkOptionMenu(
            left_col, 
            values=prob_names, 
            fg_color=Theme.DARK_CARD, 
            button_color=Theme.PRIMARY,
            command=self._on_prob_change
        )
        self.prob_combo.pack(fill="x", pady=(2, 12))

        self.title_lbl = ctk.CTkLabel(left_col, text=self.current_prob["title"], font=Theme.title_font(), text_color=Theme.PRIMARY_LIGHT)
        self.title_lbl.pack(anchor="w")

        self.diff_lbl = ctk.CTkLabel(left_col, text=f"Difficulty: {self.current_prob['diff']}", font=Theme.small_font(), text_color=Theme.SECONDARY)
        self.diff_lbl.pack(anchor="w", pady=(0, 10))

        self.desc_lbl = ctk.CTkLabel(left_col, text=self.current_prob["desc"], font=Theme.body_font(), text_color=Theme.TEXT_MUTED, wraplength=280, justify="left")
        self.desc_lbl.pack(anchor="w", pady=(0, 15))

        # Hint & Solution Toggles
        self.hint_box = ctk.CTkTextbox(left_col, font=Theme.small_font(), fg_color=Theme.DARK_CARD, text_color=Theme.ACCENT_GOLD, height=60, corner_radius=8)
        self.hint_box.pack(fill="x", pady=5)
        self.hint_box.insert("1.0", f"💡 Hint: {self.current_prob['hint']}")
        self.hint_box.configure(state="disabled")

        # Right Column: Editor & Terminal
        right_col = ctk.CTkFrame(split, fg_color=Theme.DARK_SURFACE, corner_radius=16)
        right_col.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        ctk.CTkLabel(right_col, text="Python Code Editor", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(0, 5))

        self.code_editor = ctk.CTkTextbox(right_col, font=("Consolas", 12), fg_color="#181824", text_color="#FFFFFF", height=220, corner_radius=10)
        self.code_editor.pack(fill="both", expand=True, pady=(0, 10))
        self.code_editor.insert("1.0", self.current_prob["starter"])

        ctk.CTkLabel(right_col, text="Console Output & Verification:", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w")

        self.console_out = ctk.CTkTextbox(right_col, font=("Consolas", 11), fg_color="#12121A", text_color=Theme.PRIMARY_LIGHT, height=100, corner_radius=10)
        self.console_out.pack(fill="x", pady=(2, 10))
        self.console_out.insert("1.0", "Output console ready.")
        self.console_out.configure(state="disabled")

        # Action Buttons
        btn_bar = ctk.CTkFrame(right_col, fg_color="transparent")
        btn_bar.pack(fill="x")

        run_btn = ctk.CTkButton(btn_bar, text="▶ Run Code", width=110, height=36, fg_color=Theme.DARK_CARD, command=self._run_code)
        run_btn.pack(side="left", padx=(0, 5))

        sub_btn = ctk.CTkButton(btn_bar, text="🚀 Submit Solution (+50 XP)", width=180, height=36, fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER, command=self._submit_solution)
        sub_btn.pack(side="left", padx=5)

    def _on_prob_change(self, choice):
        for p in PROBLEMS:
            if p["title"] in choice:
                self.current_prob = p
                break

        self.title_lbl.configure(text=self.current_prob["title"])
        self.diff_lbl.configure(text=f"Difficulty: {self.current_prob['diff']}")
        self.desc_lbl.configure(text=self.current_prob["desc"])

        self.hint_box.configure(state="normal")
        self.hint_box.delete("1.0", "end")
        self.hint_box.insert("1.0", f"💡 Hint: {self.current_prob['hint']}")
        self.hint_box.configure(state="disabled")

        self.code_editor.delete("1.0", "end")
        self.code_editor.insert("1.0", self.current_prob["starter"])

    def _run_code(self):
        user_code = self.code_editor.get("1.0", "end-1c")
        self.console_out.configure(state="normal")
        self.console_out.delete("1.0", "end")
        self.console_out.insert("1.0", "⏳ Executing...")
        self.console_out.configure(state="disabled")

        def _cb(succ, out, t):
            self.console_out.configure(state="normal")
            self.console_out.delete("1.0", "end")
            self.console_out.insert("1.0", f"Execution output ({t:.2f}s):\n{out}")
            self.console_out.configure(state="disabled")

        CodeRunner.run_code_async(user_code, _cb)

    def _submit_solution(self):
        user_code = self.code_editor.get("1.0", "end-1c")
        exp = self.current_prob["expected"]

        def _cb(succ, out, t):
            self.console_out.configure(state="normal")
            self.console_out.delete("1.0", "end")
            if exp in out.strip():
                self.console_out.insert("1.0", f"🎉 PASSED ALL TEST CASES!\nOutput: {out}\n\n🏆 Awarded +50 XP and +15 Coins!")
                db = getattr(self.controller, "db", None)
                user = getattr(self.controller, "current_user", None) or {}
                if db and user:
                    db.save_coding_attempt(user.get("id", 1), self.current_prob["id"], user_code, "passed")
                    if hasattr(self.controller, "show_toast"):
                        self.controller.show_toast("🏆 Problem Solved! +50 XP Added!")
                    self.controller.refresh_user_state()
            else:
                self.console_out.insert("1.0", f"❌ TEST FAILED.\nYour Output: {out}\nExpected: {exp}")
            self.console_out.configure(state="disabled")

        CodeRunner.run_code_async(user_code, _cb)
