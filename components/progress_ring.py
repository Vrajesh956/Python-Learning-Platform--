"""
Custom circular Canvas Progress Ring widget for visual percentage tracking.
"""

import tkinter as tk
import customtkinter as ctk
from utils.theme import Theme

class ProgressRing(ctk.CTkFrame):
    def __init__(self, parent, size=140, stroke_width=12, progress=0.65, title="Overall Progress", **kwargs):
        super().__init__(parent, fg_color="transparent", **kwargs)
        self.size = size
        self.stroke_width = stroke_width
        self.progress = progress

        # Canvas widget
        self.canvas = tk.Canvas(
            self, 
            width=size, 
            height=size, 
            bg=Theme.DARK_CARD, 
            highlightthickness=0
        )
        self.canvas.pack(pady=(0, 5))

        # Title Label
        self.title_label = ctk.CTkLabel(
            self, 
            text=title, 
            font=Theme.small_font(), 
            text_color=Theme.TEXT_MUTED
        )
        self.title_label.pack()

        self.draw_ring()

    def set_progress(self, progress: float, text_override=None):
        self.progress = max(0.0, min(1.0, progress))
        self.draw_ring(text_override)

    def draw_ring(self, text_override=None):
        self.canvas.delete("all")

        padding = self.stroke_width / 2 + 4
        x0 = padding
        y0 = padding
        x1 = self.size - padding
        y1 = self.size - padding

        # Background track arc
        self.canvas.create_arc(
            x0, y0, x1, y1,
            start=0, extent=359.9,
            style=tk.ARC,
            outline="#3F3F56",
            width=self.stroke_width
        )

        # Progress filled arc (Starting top at 90 degrees)
        extent_deg = -360.0 * self.progress
        if self.progress > 0:
            self.canvas.create_arc(
                x0, y0, x1, y1,
                start=90, extent=extent_deg,
                style=tk.ARC,
                outline=Theme.PRIMARY,
                width=self.stroke_width
            )

        # Center Text
        pct_text = text_override if text_override else f"{int(self.progress * 100)}%"
        self.canvas.create_text(
            self.size / 2, self.size / 2,
            text=pct_text,
            fill=Theme.TEXT_MAIN,
            font=(Theme.FONT_FAMILY, int(self.size / 7), "bold")
        )
