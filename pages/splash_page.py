"""
Animated Splash Screen page with logo, smooth progress bar, and automated startup routing.
"""

import time
import threading
import customtkinter as ctk
from utils.theme import Theme

class SplashPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        self._build_ui()
        self._start_loading()

    def _build_ui(self):
        center_frame = ctk.CTkFrame(self, fg_color="transparent")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        logo_lbl = ctk.CTkLabel(center_frame, text="🐍", font=("Segoe UI", 80))
        logo_lbl.pack(pady=(0, 10))

        title_lbl = ctk.CTkLabel(center_frame, text="PyMaster AI", font=(Theme.FONT_FAMILY, 36, "bold"), text_color=Theme.PRIMARY_LIGHT)
        title_lbl.pack()

        subtitle_lbl = ctk.CTkLabel(center_frame, text="Next-Gen Python Learning Environment", font=Theme.subtitle_font(), text_color=Theme.TEXT_MUTED)
        subtitle_lbl.pack(pady=(0, 30))

        # Progress bar
        self.progress_bar = ctk.CTkProgressBar(center_frame, width=320, height=12, corner_radius=6, progress_color=Theme.PRIMARY)
        self.progress_bar.pack(pady=10)
        self.progress_bar.set(0)

        self.status_lbl = ctk.CTkLabel(center_frame, text="Initializing database & modules...", font=Theme.small_font(), text_color=Theme.TEXT_MUTED)
        self.status_lbl.pack()

    def _start_loading(self):
        steps = [
            (300, 0.2, "Loading core modules..."),
            (600, 0.4, "Connecting SQLite database..."),
            (900, 0.6, "Loading Python curriculum & exercises..."),
            (1200, 0.8, "Preparing AI Assistant engine..."),
            (1500, 1.0, "Ready!")
        ]
        for delay, val, msg in steps:
            self.after(delay, lambda v=val, m=msg: self._update_progress(v, m))

        self.after(1900, self._on_finish)

    def _update_progress(self, val, msg):
        self.progress_bar.set(val)
        self.status_lbl.configure(text=msg)

    def _on_finish(self):
        if hasattr(self.controller, "check_session_and_route"):
            self.controller.check_session_and_route()
