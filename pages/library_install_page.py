"""
Library & Tool Installation Hub displaying 17 Python libraries/tools with description, live pip installer, and docs link.
"""

import sys
import subprocess
import threading
import webbrowser
import customtkinter as ctk
from utils.theme import Theme

LIBRARIES = [
    {"name": "Python 3.13", "category": "Core Language", "desc": "Core Python runtime interpreter.", "cmd": "python --version", "url": "https://www.python.org"},
    {"name": "VS Code", "category": "IDE / Editor", "desc": "Popular code editor for Python development.", "cmd": "code --version", "url": "https://code.visualstudio.com"},
    {"name": "Git", "category": "Version Control", "desc": "Distributed version control system.", "cmd": "git --version", "url": "https://git-scm.com"},
    {"name": "GitHub", "category": "Cloud Platform", "desc": "Cloud repository hosting for Git code.", "cmd": "gh --version", "url": "https://github.com"},
    {"name": "NumPy", "category": "Data Science", "desc": "Fundamental package for array computing.", "cmd": "pip install numpy", "url": "https://numpy.org"},
    {"name": "Pandas", "category": "Data Analysis", "desc": "Data structures & analysis tools.", "cmd": "pip install pandas", "url": "https://pandas.pydata.org"},
    {"name": "Matplotlib", "category": "Visualization", "desc": "Plotting & chart visualization library.", "cmd": "pip install matplotlib", "url": "https://matplotlib.org"},
    {"name": "Seaborn", "category": "Visualization", "desc": "Statistical data visualization based on matplotlib.", "cmd": "pip install seaborn", "url": "https://seaborn.pydata.org"},
    {"name": "Scikit-Learn", "category": "Machine Learning", "desc": "Simple tools for predictive data analysis.", "cmd": "pip install scikit-learn", "url": "https://scikit-learn.org"},
    {"name": "TensorFlow", "category": "Deep Learning", "desc": "End-to-end open source platform for machine learning.", "cmd": "pip install tensorflow", "url": "https://www.tensorflow.org"},
    {"name": "PyTorch", "category": "AI / Neural Nets", "desc": "Tensors and Dynamic neural networks in Python.", "cmd": "pip install torch torchvision", "url": "https://pytorch.org"},
    {"name": "OpenCV", "category": "Computer Vision", "desc": "Open Source Computer Vision Library.", "cmd": "pip install opencv-python", "url": "https://opencv.org"},
    {"name": "Flask", "category": "Web Framework", "desc": "Lightweight WSGI web application framework.", "cmd": "pip install flask", "url": "https://flask.palletsprojects.com"},
    {"name": "Django", "category": "Web Framework", "desc": "High-level Web framework for rapid development.", "cmd": "pip install django", "url": "https://www.djangoproject.com"},
    {"name": "SQLite", "category": "Database Engine", "desc": "Self-contained SQL database engine.", "cmd": "python -c \"import sqlite3\"", "url": "https://www.sqlite.org"},
    {"name": "Requests", "category": "HTTP Client", "desc": "Simple, elegant HTTP library for Python.", "cmd": "pip install requests", "url": "https://requests.readthedocs.io"},
    {"name": "BeautifulSoup", "category": "Web Scraping", "desc": "Screen-scraping library for HTML and XML.", "cmd": "pip install beautifulsoup4", "url": "https://www.crummy.com/software/BeautifulSoup"}
]

class LibraryInstallPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        self._build_ui()

    def _build_ui(self):
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(20, 10))

        ctk.CTkLabel(header, text="📦 Python Ecosystem & Library Installer Hub", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(header, text="Install packages directly into your local environment with live terminal output.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 0))

        # Bottom Live Terminal Console
        self.terminal_box = ctk.CTkTextbox(self, font=("Consolas", 11), fg_color="#12121A", text_color=Theme.PRIMARY_LIGHT, height=120, corner_radius=12)
        self.terminal_box.pack(fill="x", side="bottom", padx=20, pady=(5, 20))
        self.terminal_box.insert("1.0", "Terminal Console Ready. Click 'Run Install' on any package below.")
        self.terminal_box.configure(state="disabled")

        # Scrollable Grid Area
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)
        scroll.columnconfigure((0, 1, 2), weight=1)

        for idx, lib in enumerate(LIBRARIES):
            r = idx // 3
            c = idx % 3

            card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_SURFACE, corner_radius=16, border_width=1, border_color=Theme.BORDER_COLOR)
            card.grid(row=r, column=c, padx=8, pady=8, sticky="nsew")

            card_top = ctk.CTkFrame(card, fg_color="transparent")
            card_top.pack(fill="x", pady=(0, 5))

            ctk.CTkLabel(card_top, text=lib["name"], font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(side="left")
            ctk.CTkLabel(card_top, text=lib["category"], font=Theme.small_font(), text_color=Theme.SECONDARY, fg_color="#183438", corner_radius=8, padx=6, pady=2).pack(side="right")

            ctk.CTkLabel(card, text=lib["desc"], font=Theme.small_font(), text_color=Theme.TEXT_MUTED, wraplength=220, justify="left").pack(anchor="w", pady=(0, 8), expand=True)

            cmd_box = ctk.CTkEntry(card, font=("Consolas", 10), height=26, fg_color="#181824", border_width=0, text_color="#A29BFE")
            cmd_box.pack(fill="x", pady=(0, 10))
            cmd_box.insert(0, lib["cmd"])
            cmd_box.configure(state="readonly")

            # Action Buttons Row
            btn_row = ctk.CTkFrame(card, fg_color="transparent")
            btn_row.pack(fill="x")

            install_btn = ctk.CTkButton(
                btn_row, 
                text="⚡ Install", 
                font=Theme.get_font(11, "bold"), 
                fg_color=Theme.PRIMARY, 
                hover_color=Theme.PRIMARY_HOVER,
                height=30,
                width=90,
                command=lambda cmd=lib["cmd"], name=lib["name"]: self._run_pip_install(cmd, name)
            )
            install_btn.pack(side="left")

            docs_btn = ctk.CTkButton(
                btn_row, 
                text="🌐 Docs", 
                font=Theme.get_font(11, "bold"), 
                fg_color=Theme.DARK_CARD, 
                hover_color=Theme.DARK_CARD_HOVER,
                height=30,
                width=80,
                command=lambda url=lib["url"]: webbrowser.open(url)
            )
            docs_btn.pack(side="right")

    def _run_pip_install(self, command_str, pkg_name):
        self.terminal_box.configure(state="normal")
        self.terminal_box.delete("1.0", "end")
        self.terminal_box.insert("1.0", f"🚀 Executing: {command_str} for {pkg_name}...\n")
        self.terminal_box.configure(state="disabled")

        def _worker():
            try:
                proc = subprocess.Popen(
                    command_str,
                    shell=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    encoding='utf-8'
                )
                stdout, stderr = proc.communicate(timeout=60)
                out_msg = stdout if stdout.strip() else stderr
                self.after(0, lambda: self._append_terminal(f"Exit Code: {proc.returncode}\n{out_msg}"))
            except Exception as e:
                self.after(0, lambda: self._append_terminal(f"Error: {str(e)}"))

        t = threading.Thread(target=_worker, daemon=True)
        t.start()

    def _append_terminal(self, text):
        self.terminal_box.configure(state="normal")
        self.terminal_box.insert("end", text + "\n")
        self.terminal_box.configure(state="disabled")
