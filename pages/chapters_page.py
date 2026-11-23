"""
Course Chapters Catalog page — 7 Course Modules tab + All Chapters grid tab.
"""

import customtkinter as ctk
from utils.theme import Theme
from utils.curriculum_data import CHAPTERS, MODULES
from components.rich_notes_view import RichNotesView


class ChaptersPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller  = controller
        self._right_panel = None
        self._build_ui()

    # ── TOP-LEVEL LAYOUT ───────────────────────────────────────────────────
    def _build_ui(self):
        # ── Page header ──────────────────────────────────────────────────
        hdr = ctk.CTkFrame(self, fg_color="transparent")
        hdr.pack(fill="x", padx=22, pady=(16, 6))

        ctk.CTkLabel(
            hdr,
            text="📚 Python Masterclass Curriculum",
            font=(Theme.FONT_FAMILY, 22, "bold"),
            text_color=Theme.TEXT_MAIN,
        ).pack(anchor="w")

        ctk.CTkLabel(
            hdr,
            text="7 Structured Modules  •  16 Deep-Dive Chapters  •  Flashcards, Quizzes & Mini Projects",
            font=Theme.body_font(),
            text_color=Theme.TEXT_MUTED,
        ).pack(anchor="w", pady=(2, 0))

        # ── Tab bar (manual buttons) ─────────────────────────────────────
        self._tab_bar = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=10, height=44)
        self._tab_bar.pack(fill="x", padx=16, pady=(8, 0))

        self._btn_modules = ctk.CTkButton(
            self._tab_bar,
            text="📦 Course Modules",
            width=180, height=34,
            font=Theme.get_font(12, "bold"),
            fg_color=Theme.PRIMARY,
            hover_color=Theme.PRIMARY_HOVER,
            corner_radius=8,
            command=self._show_modules_view,
        )
        self._btn_modules.pack(side="left", padx=(8, 4), pady=5)

        self._btn_chapters = ctk.CTkButton(
            self._tab_bar,
            text="📖 All Chapters",
            width=160, height=34,
            font=Theme.get_font(12, "bold"),
            fg_color=Theme.DARK_CARD,
            hover_color=Theme.DARK_CARD_HOVER,
            corner_radius=8,
            command=self._show_chapters_view,
        )
        self._btn_chapters.pack(side="left", padx=4, pady=5)

        # ── Content area (single swappable frame) ─────────────────────────
        self._content = ctk.CTkFrame(self, fg_color="transparent")
        self._content.pack(fill="both", expand=True, padx=16, pady=(6, 12))

        # Build both views once; toggle visibility
        self._modules_frame  = self._make_modules_frame(self._content)
        self._chapters_frame = self._make_chapters_frame(self._content)

        # Start with Modules view
        self._show_modules_view()

    def _show_modules_view(self):
        self._chapters_frame.pack_forget()
        self._modules_frame.pack(fill="both", expand=True)
        self._btn_modules.configure(fg_color=Theme.PRIMARY)
        self._btn_chapters.configure(fg_color=Theme.DARK_CARD)

    def _show_chapters_view(self):
        self._modules_frame.pack_forget()
        self._chapters_frame.pack(fill="both", expand=True)
        self._btn_chapters.configure(fg_color=Theme.PRIMARY)
        self._btn_modules.configure(fg_color=Theme.DARK_CARD)

    # ── MODULES VIEW ───────────────────────────────────────────────────────
    def _make_modules_frame(self, parent):
        frame = ctk.CTkFrame(parent, fg_color="transparent")

        # Left sidebar
        left_col = ctk.CTkFrame(frame, fg_color=Theme.DARK_SURFACE, corner_radius=12, width=300)
        left_col.pack(side="left", fill="y", padx=(0, 6), pady=0)
        left_col.pack_propagate(False)

        ctk.CTkLabel(
            left_col,
            text="Select a Module",
            font=Theme.get_font(11, "bold"),
            text_color=Theme.PRIMARY_LIGHT,
        ).pack(anchor="w", padx=14, pady=(12, 4))

        left_scroll = ctk.CTkScrollableFrame(left_col, fg_color="transparent")
        left_scroll.pack(fill="both", expand=True, padx=4, pady=(0, 6))

        # Right notes panel
        self._right_panel = ctk.CTkFrame(frame, fg_color=Theme.DARK_SURFACE, corner_radius=12)
        self._right_panel.pack(side="left", fill="both", expand=True)

        # Placeholder
        self._show_placeholder()

        # Build module cards
        for mod in MODULES:
            self._make_module_card(left_scroll, mod)

        return frame

    def _show_placeholder(self):
        for w in self._right_panel.winfo_children():
            w.destroy()
        ctk.CTkLabel(
            self._right_panel,
            text="👈  Click a module card to view its full notes",
            font=(Theme.FONT_FAMILY, 14),
            text_color=Theme.TEXT_MUTED,
            justify="center",
        ).pack(expand=True)

    # Accent colours per module (all valid 6-char hex)
    _ACCENTS = {
        1: "#6C63FF", 2: "#00C9A7", 3: "#FF6B6B",
        4: "#FFB347", 5: "#4FC3F7", 6: "#AB47BC", 7: "#66BB6A",
    }

    def _make_module_card(self, parent, mod):
        accent = self._ACCENTS.get(mod["id"], Theme.PRIMARY)

        card = ctk.CTkFrame(
            parent,
            fg_color=Theme.DARK_CARD,
            corner_radius=12,
            border_width=2,
            border_color=Theme.BORDER_COLOR,
        )
        card.pack(fill="x", padx=6, pady=5)

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="x", padx=12, pady=10)

        # Top row: badge + icon
        top = ctk.CTkFrame(inner, fg_color="transparent")
        top.pack(fill="x")

        ctk.CTkLabel(
            top,
            text=f"MODULE {mod['id']}",
            font=Theme.get_font(9, "bold"),
            text_color=accent,
            fg_color=Theme.DARK_SURFACE,   # solid bg, no 8-char hex
            corner_radius=6,
            padx=6, pady=2,
        ).pack(side="left")

        ctk.CTkLabel(top, text=mod["icon"], font=("Segoe UI", 18)).pack(side="right")

        # Title
        ctk.CTkLabel(
            inner,
            text=mod["title"],
            font=Theme.get_font(13, "bold"),
            text_color=Theme.TEXT_MAIN,
            justify="left",
        ).pack(anchor="w", pady=(6, 2))

        ch_count = len(mod["chapters"])
        ctk.CTkLabel(
            inner,
            text=f"📖 {ch_count} Chapter{'s' if ch_count > 1 else ''}",
            font=Theme.small_font(),
            text_color=Theme.TEXT_MUTED,
        ).pack(anchor="w")

        ctk.CTkLabel(
            inner,
            text=mod["description"],
            font=Theme.small_font(),
            text_color=Theme.TEXT_MUTED,
            wraplength=234,
            justify="left",
        ).pack(anchor="w", pady=(4, 8))

        ctk.CTkButton(
            inner,
            text="📝 View Module Notes",
            height=30,
            font=Theme.get_font(11, "bold"),
            fg_color=accent,
            hover_color=Theme.PRIMARY_HOVER,
            corner_radius=8,
            command=lambda m=mod, a=accent: self._show_module_notes(m, a),
        ).pack(fill="x")

    def _show_module_notes(self, mod, accent):
        for w in self._right_panel.winfo_children():
            w.destroy()

        # Header strip
        hdr = ctk.CTkFrame(self._right_panel, fg_color=Theme.DARK_CARD, corner_radius=10)
        hdr.pack(fill="x", padx=8, pady=(8, 0))

        ctk.CTkLabel(
            hdr,
            text=f"{mod['icon']}  Module {mod['id']}: {mod['title']}",
            font=(Theme.FONT_FAMILY, 15, "bold"),
            text_color=accent,
        ).pack(side="left", padx=16, pady=10)

        ch_tags = "  ".join([f"Ch {c}" for c in mod["chapters"]])
        ctk.CTkLabel(
            hdr,
            text=f"📖 Covers: {ch_tags}",
            font=Theme.small_font(),
            text_color=Theme.TEXT_MUTED,
        ).pack(side="right", padx=16)

        notes_view = RichNotesView(
            self._right_panel,
            notes_text=mod.get("notes", "No notes available."),
        )
        notes_view.pack(fill="both", expand=True, padx=8, pady=8)

    # ── ALL CHAPTERS VIEW ──────────────────────────────────────────────────
    def _make_chapters_frame(self, parent):
        frame = ctk.CTkFrame(parent, fg_color="transparent")

        scroll = ctk.CTkScrollableFrame(frame, fg_color="transparent")
        scroll.pack(fill="both", expand=True)
        scroll.columnconfigure((0, 1, 2), weight=1)

        db      = getattr(self.controller, "db", None)
        user    = getattr(self.controller, "current_user", None) or {}
        user_id = user.get("id", 1)
        progress_data = db.get_all_chapters_progress(user_id) if db else {}

        for idx, chap in enumerate(CHAPTERS):
            chap_id = chap["id"]
            prog    = progress_data.get(chap_id, {})
            status  = prog.get("status", "unlocked" if chap_id == 1 else "locked")

            card = ctk.CTkFrame(
                scroll,
                fg_color=Theme.DARK_SURFACE if status != "locked" else "#141420",
                corner_radius=16,
                border_width=1,
                border_color=(
                    Theme.PRIMARY    if status == "unlocked" else
                    Theme.SUCCESS    if status == "completed" else
                    Theme.BORDER_COLOR
                ),
            )
            card.grid(row=idx // 3, column=idx % 3, padx=8, pady=8, sticky="nsew")

            inner = ctk.CTkFrame(card, fg_color="transparent")
            inner.pack(fill="both", expand=True, padx=16, pady=16)

            # Icon + badge
            top = ctk.CTkFrame(inner, fg_color="transparent")
            top.pack(fill="x", pady=(0, 8))
            ctk.CTkLabel(top, text=chap["icon"], font=("Segoe UI", 28)).pack(side="left")

            if status == "completed":
                bt, bc, bb = "Completed ✅", Theme.SUCCESS,   "#122A20"
            elif status == "unlocked":
                bt, bc, bb = "Unlocked 🔓",  Theme.SECONDARY, "#0F2630"
            else:
                bt, bc, bb = "Locked 🔒",    Theme.TEXT_MUTED, "#1E1E2C"

            ctk.CTkLabel(
                top, text=bt,
                font=Theme.small_font(), text_color=bc,
                fg_color=bb, corner_radius=10, padx=8, pady=2,
            ).pack(side="right")

            ctk.CTkLabel(
                inner,
                text=f"Ch {chap_id}: {chap['title']}",
                font=Theme.subtitle_font(),
                text_color=Theme.TEXT_MAIN,
            ).pack(anchor="w", pady=(0, 4))

            ctk.CTkLabel(
                inner,
                text=chap["description"],
                font=Theme.small_font(),
                text_color=Theme.TEXT_MUTED,
                wraplength=220,
                justify="left",
            ).pack(anchor="w", pady=(0, 12), expand=True)

            is_locked = status == "locked"
            ctk.CTkButton(
                inner,
                text=(
                    "🔒 Locked"         if is_locked else
                    "Review Chapter 🔄" if status == "completed" else
                    "Start Chapter ▶"
                ),
                font=Theme.get_font(11, "bold"),
                fg_color=(
                    Theme.DARK_CARD if is_locked else
                    Theme.SUCCESS   if status == "completed" else
                    Theme.PRIMARY
                ),
                hover_color=Theme.PRIMARY_HOVER if not is_locked else Theme.DARK_CARD,
                state="disabled" if is_locked else "normal",
                corner_radius=12,
                height=34,
                command=lambda cid=chap_id: self.controller.open_chapter(cid),
            ).pack(fill="x")

        return frame
