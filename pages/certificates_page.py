"""
Certificates Page for generating and downloading official PDF certificates of course completion.
"""

import os
import webbrowser
import customtkinter as ctk
from utils.theme import Theme
from utils.certificate_gen import generate_pdf_certificate

class CertificatesPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        self._build_ui()

    def _build_ui(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(20, 10))

        ctk.CTkLabel(header, text="📜 Python Graduate Certificate", font=(Theme.FONT_FAMILY, 24, "bold"), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(header, text="Complete all 16 course chapters to unlock your official verified PDF Certificate of Achievement.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 0))

        user = getattr(self.controller, "current_user", None) or {}
        db = getattr(self.controller, "db", None)
        user_id = user.get("id", 1)

        name = user.get("name", "Alex Mercer")
        level = user.get("learning_level", "Beginner")
        xp = user.get("xp", 350)

        # Calculate chapter completion
        all_chaps = db.get_all_chapters_progress(user_id) if db else {}
        completed_cnt = sum(1 for c in all_chaps.values() if c.get("status") == "completed")
        total_chaps = 16
        is_completed = (completed_cnt >= total_chaps)
        completion_pct = int((completed_cnt / float(total_chaps)) * 100)

        # Progress Status Banner Card
        status_card = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=16, border_width=1, border_color=Theme.SUCCESS if is_completed else Theme.BORDER_COLOR)
        status_card.pack(fill="x", padx=40, pady=(10, 5))

        st_inner = ctk.CTkFrame(status_card, fg_color="transparent")
        st_inner.pack(fill="both", expand=True, padx=20, pady=14)

        if is_completed:
            ctk.CTkLabel(st_inner, text="🎉 COURSE COMPLETED (16/16 Chapters)", font=Theme.subtitle_font(), text_color=Theme.SUCCESS).pack(anchor="w")
            ctk.CTkLabel(st_inner, text="Congratulations! You have fulfilled all curriculum requirements and unlocked your verified PDF Certificate.", font=Theme.body_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(2, 0))
        else:
            ctk.CTkLabel(st_inner, text=f"🔒 CERTIFICATE LOCKED: {completed_cnt} / {total_chaps} Chapters Completed ({completion_pct}%)", font=Theme.subtitle_font(), text_color=Theme.WARNING).pack(anchor="w")
            ctk.CTkLabel(st_inner, text=f"You need to complete {total_chaps - completed_cnt} more chapter(s) to unlock certificate generation.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 8))

            progress_bar = ctk.CTkProgressBar(st_inner, fg_color=Theme.DARK_CARD, progress_color=Theme.PRIMARY, height=10)
            progress_bar.pack(fill="x")
            progress_bar.set(completed_cnt / float(total_chaps))

        # Certificate Visual Preview Card
        preview_card = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, corner_radius=20, border_width=2, border_color=Theme.PRIMARY if is_completed else Theme.BORDER_COLOR)
        preview_card.pack(fill="both", expand=True, padx=40, pady=15)

        inner = ctk.CTkFrame(preview_card, fg_color=Theme.DARK_CARD if is_completed else "#141420", corner_radius=14)
        inner.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(inner, text="🎓 PyMaster AI Learning Platform", font=(Theme.FONT_FAMILY, 22, "bold"), text_color=Theme.PRIMARY_LIGHT).pack(pady=(20, 5))
        ctk.CTkLabel(inner, text="CERTIFICATE OF ACHIEVEMENT", font=Theme.get_font(12, "bold"), text_color=Theme.SECONDARY).pack(pady=(0, 15))

        ctk.CTkLabel(inner, text="This is to certify that", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack()
        ctk.CTkLabel(inner, text=name, font=(Theme.FONT_FAMILY, 26, "bold"), text_color=Theme.TEXT_MAIN).pack(pady=4)

        ctk.CTkLabel(inner, text=f"has successfully completed the Python 3.13 Curriculum ({level} Level)", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(pady=(0, 10))
        ctk.CTkLabel(inner, text=f"🏆 Earned: {xp:,} XP  |  Seal of Excellence Passed", font=Theme.subtitle_font(), text_color=Theme.ACCENT_GOLD).pack(pady=(0, 20))

        # Action Buttons
        btn_box = ctk.CTkFrame(preview_card, fg_color="transparent")
        btn_box.pack(pady=(0, 15))

        gen_btn = ctk.CTkButton(
            btn_box, 
            text="📥 Download PDF Certificate" if is_completed else "🔒 Locked (Complete All 16 Chapters)", 
            font=Theme.subtitle_font(), 
            fg_color=Theme.PRIMARY if is_completed else Theme.DARK_CARD, 
            hover_color=Theme.PRIMARY_HOVER if is_completed else Theme.DARK_CARD,
            text_color=Theme.TEXT_MAIN if is_completed else Theme.TEXT_MUTED,
            state="normal" if is_completed else "disabled",
            corner_radius=16,
            height=45,
            width=320,
            command=self._generate_pdf
        )
        gen_btn.pack()

        self.status_lbl = ctk.CTkLabel(preview_card, text="", font=Theme.small_font(), text_color=Theme.SUCCESS)
        self.status_lbl.pack(pady=(0, 10))

    def _generate_pdf(self):
        user = getattr(self.controller, "current_user", None) or {}
        name = user.get("name", "Alex Mercer")
        level = user.get("learning_level", "Beginner")
        xp = user.get("xp", 350)

        try:
            pdf_path = generate_pdf_certificate(name, level, xp)
            self.status_lbl.configure(text=f"✅ PDF Certificate Generated!\nSaved to: {pdf_path}")
            if hasattr(self.controller, "show_toast"):
                self.controller.show_toast("📜 Certificate generated successfully!")
            webbrowser.open(os.path.abspath(pdf_path))
        except Exception as e:
            self.status_lbl.configure(text=f"❌ Error generating certificate: {str(e)}", text_color=Theme.ERROR)

