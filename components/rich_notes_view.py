"""
Rich Markdown & Content Viewer Component for PyMaster AI.
Parses raw Markdown strings into clean, beautifully styled CustomTkinter GUI widgets.
"""

import customtkinter as ctk
from utils.theme import Theme

class RichNotesView(ctk.CTkScrollableFrame):
    def __init__(self, parent, notes_text="", **kwargs):
        super().__init__(parent, fg_color="transparent", **kwargs)
        self.notes_text = notes_text
        self._build_ui()

    def set_notes(self, notes_text):
        self.notes_text = notes_text
        self._build_ui()

    def _build_ui(self):
        # Clear previous children
        for child in self.winfo_children():
            child.destroy()

        if not self.notes_text:
            ctk.CTkLabel(self, text="No notes available.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(pady=20)
            return

        lines = self.notes_text.strip().split("\n")
        in_code_block = False
        code_lines = []

        for line in lines:
            raw_line = line.rstrip()
            stripped = raw_line.strip()

            # Handle Code Blocks (```python ... ```)
            if stripped.startswith("```"):
                if in_code_block:
                    # End code block -> render code container
                    code_str = "\n".join(code_lines)
                    self._render_code_block(code_str)
                    code_lines = []
                    in_code_block = False
                else:
                    in_code_block = True
                continue

            if in_code_block:
                code_lines.append(raw_line)
                continue

            if not stripped:
                continue

            # Handle Main Section Header (### Title)
            if stripped.startswith("### "):
                title_text = stripped.replace("### ", "").strip()
                hdr_frame = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=12, border_width=1, border_color=Theme.BORDER_GLOW)
                hdr_frame.pack(fill="x", pady=(14, 8), padx=2)
                
                hdr_inner = ctk.CTkFrame(hdr_frame, fg_color="transparent")
                hdr_inner.pack(fill="x", padx=14, pady=10)
                
                ctk.CTkLabel(hdr_inner, text=title_text, font=(Theme.FONT_FAMILY, 16, "bold"), text_color=Theme.PRIMARY_LIGHT, justify="left").pack(anchor="w")

            # Handle Sub Header (#### Title)
            elif stripped.startswith("#### "):
                title_text = stripped.replace("#### ", "").strip()
                sub_lbl = ctk.CTkLabel(self, text=title_text, font=Theme.subtitle_font(), text_color=Theme.SECONDARY, justify="left")
                sub_lbl.pack(anchor="w", pady=(10, 4), padx=4)

            # Handle Bullet Points (- **Title**: Desc or - Item)
            elif stripped.startswith("- "):
                bullet_text = stripped[2:].strip()
                bullet_frame = ctk.CTkFrame(self, fg_color=Theme.DARK_CARD, corner_radius=10, border_width=1, border_color=Theme.BORDER_COLOR)
                bullet_frame.pack(fill="x", pady=3, padx=4)

                inner_b = ctk.CTkFrame(bullet_frame, fg_color="transparent")
                inner_b.pack(fill="x", padx=12, pady=8)

                # Bullet Icon
                ctk.CTkLabel(inner_b, text="🔹", font=("Segoe UI", 11)).pack(side="left", padx=(0, 8), anchor="n")

                clean_text = bullet_text.replace("`", "")
                if "**" in clean_text:
                    parts = clean_text.split("**")
                    # parts[1] is bold title, parts[2] is description
                    bold_title = parts[1].strip()
                    rest_desc = parts[2].strip() if len(parts) > 2 else ""

                    lbl_box = ctk.CTkFrame(inner_b, fg_color="transparent")
                    lbl_box.pack(side="left", fill="x", expand=True)

                    title_l = ctk.CTkLabel(lbl_box, text=bold_title, font=Theme.get_font(12, "bold"), text_color=Theme.TEXT_MAIN, justify="left")
                    title_l.pack(anchor="w")

                    if rest_desc:
                        desc_l = ctk.CTkLabel(lbl_box, text=rest_desc, font=Theme.body_font(), text_color=Theme.TEXT_MUTED, wraplength=650, justify="left")
                        desc_l.pack(anchor="w")
                else:
                    item_lbl = ctk.CTkLabel(inner_b, text=clean_text, font=Theme.body_font(), text_color=Theme.TEXT_MAIN, wraplength=650, justify="left")
                    item_lbl.pack(side="left", fill="x", expand=True)

            # Handle Regular Paragraph Text
            else:
                clean_line = stripped.replace("**", "").replace("`", "")
                para_lbl = ctk.CTkLabel(self, text=clean_line, font=Theme.body_font(), text_color=Theme.TEXT_MUTED, wraplength=680, justify="left")
                para_lbl.pack(anchor="w", pady=4, padx=6)

    def _render_code_block(self, code_str):
        code_card = ctk.CTkFrame(self, fg_color="#12121A", corner_radius=12, border_width=1, border_color=Theme.BORDER_COLOR)
        code_card.pack(fill="x", pady=8, padx=4)

        # Code Header Bar
        top_bar = ctk.CTkFrame(code_card, fg_color="#181824", corner_radius=10, height=34)
        top_bar.pack(fill="x", padx=2, pady=(2, 0))

        lbl = ctk.CTkLabel(top_bar, text="🐍 Python Code Snippet", font=Theme.small_font(), text_color=Theme.SECONDARY)
        lbl.pack(side="left", padx=12)

        def _copy():
            self.clipboard_clear()
            self.clipboard_append(code_str)
            copy_btn.configure(text="✅ Copied!")
            self.after(1800, lambda: copy_btn.configure(text="📋 Copy Code"))

        copy_btn = ctk.CTkButton(
            top_bar, 
            text="📋 Copy Code", 
            width=85, 
            height=24, 
            font=Theme.small_font(), 
            fg_color=Theme.DARK_CARD, 
            hover_color=Theme.PRIMARY,
            command=_copy
        )
        copy_btn.pack(side="right", padx=8)

        # Code Text Display
        line_count = len(code_str.split("\n"))
        box_height = max(50, min(180, line_count * 22 + 10))

        code_box = ctk.CTkTextbox(
            code_card, 
            font=("Consolas", 11), 
            fg_color="transparent", 
            text_color="#C4B5FD", 
            height=box_height,
            border_width=0
        )
        code_box.pack(fill="x", padx=10, pady=8)
        code_box.insert("1.0", code_str)
        code_box.configure(state="disabled")
