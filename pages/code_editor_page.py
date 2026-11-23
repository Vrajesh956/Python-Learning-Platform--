"""
Built-in Python IDE Code Editor featuring line numbers, file operations, output/error consoles, and subprocess execution.
"""

import os
import tkinter as tk
from tkinter import filedialog
import customtkinter as ctk
from utils.theme import Theme
from components.code_runner import CodeRunner

class CodeEditorPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self.current_filepath = None

        self._build_ui()

    def _build_ui(self):
        # IDE Top Action Toolbar
        toolbar = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, height=48, corner_radius=0)
        toolbar.pack(fill="x")

        title_icon = ctk.CTkLabel(toolbar, text="⚡ PyMaster IDE", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT)
        title_icon.pack(side="left", padx=15)

        # File actions
        new_btn = ctk.CTkButton(toolbar, text="📄 New", width=70, height=30, fg_color=Theme.DARK_CARD, command=self._new_file)
        new_btn.pack(side="left", padx=3)

        open_btn = ctk.CTkButton(toolbar, text="📂 Open", width=70, height=30, fg_color=Theme.DARK_CARD, command=self._open_file)
        open_btn.pack(side="left", padx=3)

        save_btn = ctk.CTkButton(toolbar, text="💾 Save", width=70, height=30, fg_color=Theme.DARK_CARD, command=self._save_file)
        save_btn.pack(side="left", padx=3)

        # Run / Stop actions
        run_btn = ctk.CTkButton(toolbar, text="▶ Run (F5)", width=90, height=32, fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER, command=self._run_code)
        run_btn.pack(side="left", padx=(15, 3))

        # Main Split Editor Area
        editor_split = ctk.CTkFrame(self, fg_color="transparent")
        editor_split.pack(fill="both", expand=True, padx=15, pady=10)

        # File path header
        self.file_label = ctk.CTkLabel(editor_split, text="File: untitled.py", font=Theme.small_font(), text_color=Theme.TEXT_MUTED)
        self.file_label.pack(anchor="w", pady=(0, 4))

        # Code Editor Text Box
        self.code_text = ctk.CTkTextbox(
            editor_split, 
            font=("Consolas", 13), 
            fg_color="#181824", 
            text_color="#F8F8F2", 
            corner_radius=10, 
            undo=True
        )
        self.code_text.pack(fill="both", expand=True, pady=(0, 10))

        default_starter = (
            "# PyMaster AI Built-in IDE\n"
            "# Write your Python code below and click ▶ Run (F5)\n\n"
            "def calculate_stats(numbers):\n"
            "    total = sum(numbers)\n"
            "    avg = total / len(numbers)\n"
            "    return total, avg\n\n"
            "nums = [10, 25, 40, 55, 70]\n"
            "total_sum, average = calculate_stats(nums)\n"
            "print(f'Numbers: {nums}')\n"
            "print(f'Total Sum: {total_sum}')\n"
            "print(f'Average: {average:.2f}')\n"
        )
        self.code_text.insert("1.0", default_starter)

        # Bottom Console Output Box
        console_frame = ctk.CTkFrame(editor_split, fg_color=Theme.DARK_SURFACE, height=160, corner_radius=12)
        console_frame.pack(fill="x")
        console_frame.pack_propagate(False)

        ctk.CTkLabel(console_frame, text="💻 Execution Console Output / Errors:", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w")

        self.console_text = ctk.CTkTextbox(console_frame, font=("Consolas", 11), fg_color="#12121A", text_color="#A29BFE", corner_radius=8)
        self.console_text.pack(fill="both", expand=True, pady=(4, 0))
        self.console_text.insert("1.0", "IDE Ready. Click ▶ Run (F5) to execute script.")
        self.console_text.configure(state="disabled")

    def _new_file(self):
        self.current_filepath = None
        self.file_label.configure(text="File: untitled.py")
        self.code_text.delete("1.0", "end")

    def _open_file(self):
        path = filedialog.askopenfilename(filetypes=[("Python Files", "*.py"), ("All Files", "*.*")])
        if path:
            self.current_filepath = path
            self.file_label.configure(text=f"File: {os.path.basename(path)}")
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            self.code_text.delete("1.0", "end")
            self.code_text.insert("1.0", content)

    def _save_file(self):
        if not self.current_filepath:
            path = filedialog.asksaveasfilename(defaultextension=".py", filetypes=[("Python Files", "*.py")])
            if not path:
                return
            self.current_filepath = path

        content = self.code_text.get("1.0", "end-1c")
        with open(self.current_filepath, "w", encoding="utf-8") as f:
            f.write(content)
        self.file_label.configure(text=f"File: {os.path.basename(self.current_filepath)} (Saved)")

    def _run_code(self):
        code = self.code_text.get("1.0", "end-1c")
        self.console_text.configure(state="normal")
        self.console_text.delete("1.0", "end")
        self.console_text.insert("1.0", "⏳ Executing Python script...")
        self.console_text.configure(state="disabled")

        def _cb(succ, out, elapsed):
            self.console_text.configure(state="normal")
            self.console_text.delete("1.0", "end")
            color_tag = "✅ Execution Successful" if succ else "❌ Execution Error"
            self.console_text.insert("1.0", f"{color_tag} ({elapsed:.2f}s):\n----------------------------------------\n{out}")
            self.console_text.configure(state="disabled")

        CodeRunner.run_code_async(code, _cb)
