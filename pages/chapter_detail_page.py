"""
Chapter Detail View featuring 7 interactive tabs: Video, Notes, Flashcards, Code Examples, Practice, MCQ Quiz, and Mini Project.
"""

import customtkinter as ctk
from utils.theme import Theme
from utils.curriculum_data import get_chapter_by_id
from components.video_player import VideoPlayer
from components.flashcard_widget import FlashcardWidget
from components.code_runner import CodeRunner
from components.rich_notes_view import RichNotesView

class ChapterDetailPage(ctk.CTkFrame):
    def __init__(self, parent, controller, chapter_id=1, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self.chapter_id = chapter_id
        self.chapter_data = get_chapter_by_id(chapter_id)

        self._build_ui()

    def _build_ui(self):
        # Header navigation bar
        top_bar = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, height=50, corner_radius=0)
        top_bar.pack(fill="x")

        back_btn = ctk.CTkButton(
            top_bar, 
            text="⬅ Back to Chapters", 
            width=140, 
            height=32, 
            fg_color=Theme.DARK_CARD, 
            hover_color=Theme.DARK_CARD_HOVER,
            command=lambda: self.controller.show_page("chapters")
        )
        back_btn.pack(side="left", padx=15, pady=8)

        title_lbl = ctk.CTkLabel(
            top_bar, 
            text=f"{self.chapter_data['icon']} Chapter {self.chapter_id}: {self.chapter_data['title']}", 
            font=Theme.subtitle_font(), 
            text_color=Theme.TEXT_MAIN
        )
        title_lbl.pack(side="left", padx=10)

        # Mark Complete Button
        complete_btn = ctk.CTkButton(
            top_bar, 
            text="✅ Mark Complete (+150 XP)", 
            font=Theme.get_font(11, "bold"), 
            fg_color=Theme.SUCCESS, 
            hover_color="#00A382",
            height=32,
            command=self._mark_complete
        )
        complete_btn.pack(side="right", padx=15, pady=8)

        # Tabview for 7 Chapter Modules
        self.tabview = ctk.CTkTabview(
            self, 
            fg_color=Theme.DARK_SURFACE, 
            segmented_button_fg_color=Theme.DARK_CARD, 
            segmented_button_selected_color=Theme.PRIMARY,
            segmented_button_selected_hover_color=Theme.PRIMARY_HOVER,
            corner_radius=16
        )
        self.tabview.pack(fill="both", expand=True, padx=20, pady=15)

        self.t_video = self.tabview.add("🎬 Video Lesson")
        self.t_notes = self.tabview.add("📝 Notes")
        self.t_cards = self.tabview.add("🎴 Flashcards")
        self.t_examples = self.tabview.add("⚡ Examples")
        self.t_practice = self.tabview.add("💻 Practice")
        self.t_mcq = self.tabview.add("❓ MCQ Quiz")
        self.t_project = self.tabview.add("🚀 Mini Project")

        self._build_video_tab()
        self._build_notes_tab()
        self._build_cards_tab()
        self._build_examples_tab()
        self._build_practice_tab()
        self._build_mcq_tab()
        self._build_project_tab()

    def _build_video_tab(self):
        user = getattr(self.controller, "current_user", None) or {}
        db = getattr(self.controller, "db", None)

        v_player = VideoPlayer(
            self.t_video, 
            video_path=self.chapter_data.get("video", ""), 
            chapter_title=self.chapter_data["title"],
            user_id=user.get("id", 1),
            chapter_id=self.chapter_id,
            db=db
        )
        v_player.pack(fill="both", expand=True, padx=10, pady=10)

    def _build_notes_tab(self):
        notes_str = self.chapter_data.get("notes", "No notes available.")
        rich_view = RichNotesView(self.t_notes, notes_text=notes_str)
        rich_view.pack(fill="both", expand=True, padx=10, pady=10)

    def _build_cards_tab(self):
        cards = self.chapter_data.get("flashcards", [])
        if not cards:
            ctk.CTkLabel(self.t_cards, text="No flashcards for this chapter.", font=Theme.subtitle_font()).pack(pady=40)
            return

        scroll = ctk.CTkScrollableFrame(self.t_cards, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=10, pady=10)
        scroll.columnconfigure((0, 1), weight=1)

        for i, card_info in enumerate(cards):
            r = i // 2
            c = i % 2
            fc = FlashcardWidget(
                scroll,
                card_id=card_info["id"],
                title=card_info["title"],
                front_text=card_info["front"],
                back_text=card_info["back"],
                code_example=card_info.get("code", ""),
                category=card_info.get("category", "Basics"),
                height=260
            )
            fc.grid(row=r, column=c, padx=10, pady=10, sticky="nsew")

    def _build_examples_tab(self):
        examples = self.chapter_data.get("examples", [])
        scroll = ctk.CTkScrollableFrame(self.t_examples, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=10, pady=10)

        for ex in examples:
            card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_CARD, corner_radius=14)
            card.pack(fill="x", pady=8)

            ctk.CTkLabel(card, text=f"💡 {ex['title']}", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(anchor="w", padx=12, pady=(10, 4))

            code_box = ctk.CTkTextbox(card, font=("Consolas", 12), fg_color="#181824", text_color="#A29BFE", height=120, corner_radius=8)
            code_box.pack(fill="x", padx=12, pady=(0, 8))
            code_box.insert("1.0", ex["code"])

            # Console output header
            ctk.CTkLabel(card, text="Console Output:", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", padx=12)

            out_box = ctk.CTkTextbox(card, font=("Consolas", 11), fg_color="#0D0D1A", text_color=Theme.SUCCESS, height=90, corner_radius=8)
            out_box.pack(fill="x", padx=12, pady=(2, 8))
            out_box.insert("1.0", "Click ▶ Run Snippet to see output here.")
            out_box.configure(state="disabled")

            run_btn = ctk.CTkButton(card, text="▶ Run Snippet", width=130, height=32, fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER)
            run_btn.pack(anchor="w", padx=12, pady=(0, 10))

            def _run_ex(code=ex["code"], ob=out_box, btn=run_btn):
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
                        btn.configure(state="normal", text="▶ Run Snippet")
                    self.after(0, _update)

                CodeRunner.run_code_async(code, _cb)

            run_btn.configure(command=_run_ex)

    def _build_practice_tab(self):
        pract = self.chapter_data.get("practice", {})
        if not pract:
            return

        frame = ctk.CTkFrame(self.t_practice, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=15, pady=15)

        ctk.CTkLabel(frame, text=f"🎯 Practice Challenge: {pract.get('title', '')}", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w")
        ctk.CTkLabel(frame, text=pract.get("desc", ""), font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 10))

        code_box = ctk.CTkTextbox(frame, font=("Consolas", 12), fg_color="#181824", text_color="#FFFFFF", height=180, corner_radius=10)
        code_box.pack(fill="x", pady=(0, 8))
        code_box.insert("1.0", pract.get("initial_code", ""))

        ctk.CTkLabel(frame, text="Console Output:", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(4, 0))

        out_box = ctk.CTkTextbox(frame, font=("Consolas", 11), fg_color="#0D0D1A", text_color=Theme.SUCCESS, height=130, corner_radius=10)
        out_box.pack(fill="x", pady=(2, 10))
        out_box.insert("1.0", "Console Output will appear here after clicking Run Code.")
        out_box.configure(state="disabled")

        run_btn = ctk.CTkButton(frame, text="▶ Run & Verify Practice Code", fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER, height=36)
        run_btn.pack(anchor="w")

        def _eval_practice():
            user_code = code_box.get("1.0", "end-1c")
            run_btn.configure(state="disabled", text="⏳ Running...")
            out_box.configure(state="normal")
            out_box.delete("1.0", "end")
            out_box.insert("1.0", "⏳ Executing test runner...")
            out_box.configure(state="disabled")

            def _cb(succ, out, elapsed):
                def _update():
                    out_box.configure(state="normal")
                    out_box.delete("1.0", "end")
                    exp = pract.get("expected_output", "").strip()
                    if exp and exp in out.strip():
                        out_box.insert("1.0", f"✅ TEST PASSED!  [{elapsed:.3f}s]\n\nOutput:\n{out}\n\n🏆 Rewards: +25 XP Added!")
                        db = getattr(self.controller, "db", None)
                        user = getattr(self.controller, "current_user", None) or {}
                        if db and user:
                            db.add_user_rewards(user.get("id", 1), 25, 5)
                    else:
                        prefix = "✅" if succ else "❌"
                        out_box.insert("1.0", f"{prefix} [{elapsed:.3f}s]\nOutput:\n{out}\n\nExpected: {exp}")
                    out_box.configure(state="disabled")
                    run_btn.configure(state="normal", text="▶ Run & Verify Practice Code")
                self.after(0, _update)

            CodeRunner.run_code_async(user_code, _cb)

        run_btn.configure(command=_eval_practice)

    def _build_mcq_tab(self):
        mcqs = self.chapter_data.get("mcq", [])
        if not mcqs:
            ctk.CTkLabel(self.t_mcq, text="No quiz available for this chapter.").pack(pady=30)
            return

        scroll = ctk.CTkScrollableFrame(self.t_mcq, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=10, pady=10)

        self.mcq_vars = {}
        for idx, q_item in enumerate(mcqs):
            card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_CARD, corner_radius=14)
            card.pack(fill="x", pady=8)

            ctk.CTkLabel(card, text=f"Question {idx+1}: {q_item['q']}", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN, wraplength=550, justify="left").pack(anchor="w", pady=(0, 10))

            var = ctk.IntVar(value=-1)
            self.mcq_vars[idx] = (var, q_item)

            for opt_idx, opt_text in enumerate(q_item["options"]):
                rb = ctk.CTkRadioButton(
                    card, 
                    text=opt_text, 
                    value=opt_idx, 
                    variable=var, 
                    font=Theme.body_font(), 
                    text_color=Theme.TEXT_MUTED,
                    fg_color=Theme.PRIMARY
                )
                rb.pack(anchor="w", pady=3, padx=10)

        self.quiz_status = ctk.CTkLabel(scroll, text="", font=Theme.subtitle_font())
        self.quiz_status.pack(pady=10)

        sub_btn = ctk.CTkButton(scroll, text="Submit Quiz Answers", fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER, height=40, command=self._grade_quiz)
        sub_btn.pack(pady=10)

    def _grade_quiz(self):
        score = 0
        total = len(self.mcq_vars)
        for idx, (var, q_item) in self.mcq_vars.items():
            if var.get() == q_item["answer"]:
                score += 1

        pct = int((score / total) * 100) if total > 0 else 0
        self.quiz_status.configure(text=f"🎯 Quiz Result: {score}/{total} Correct ({pct}%)", text_color=Theme.SUCCESS if pct>=70 else Theme.WARNING)

        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        if db and user and pct >= 70:
            db.add_user_rewards(user.get("id", 1), 50, 10)

    def _build_project_tab(self):
        proj = self.chapter_data.get("mini_project", {})
        if not proj:
            return

        frame = ctk.CTkFrame(self.t_project, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=15, pady=15)

        ctk.CTkLabel(frame, text=f"🚀 {proj.get('title', '')}", font=Theme.subtitle_font(), text_color=Theme.PRIMARY_LIGHT).pack(anchor="w")
        ctk.CTkLabel(frame, text=proj.get("desc", ""), font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(2, 10))

        code_box = ctk.CTkTextbox(frame, font=("Consolas", 12), fg_color="#181824", text_color="#FFFFFF", height=200, corner_radius=10)
        code_box.pack(fill="x", pady=(0, 8))
        code_box.insert("1.0", proj.get("starter_code", ""))

        ctk.CTkLabel(frame, text="Console Output:", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(4, 0))

        out_box = ctk.CTkTextbox(frame, font=("Consolas", 11), fg_color="#0D0D1A", text_color=Theme.SUCCESS, height=140, corner_radius=10)
        out_box.pack(fill="x", pady=(2, 10))
        out_box.insert("1.0", "Run Mini Project Code to test output.")
        out_box.configure(state="disabled")

        run_btn = ctk.CTkButton(frame, text="▶ Run Mini Project Code", fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER, height=36)
        run_btn.pack(anchor="w")

        def _run_proj():
            code = code_box.get("1.0", "end-1c")
            run_btn.configure(state="disabled", text="⏳ Running...")
            out_box.configure(state="normal")
            out_box.delete("1.0", "end")
            out_box.insert("1.0", "⏳ Executing Mini Project...")
            out_box.configure(state="disabled")

            def _cb(succ, out, elapsed):
                def _update():
                    out_box.configure(state="normal")
                    out_box.delete("1.0", "end")
                    prefix = "✅" if succ else "❌"
                    out_box.insert("1.0", f"{prefix} [{elapsed:.3f}s]\n{out}")
                    out_box.configure(state="disabled")
                    run_btn.configure(state="normal", text="▶ Run Mini Project Code")
                self.after(0, _update)

            CodeRunner.run_code_async(code, _cb)

        run_btn.configure(command=_run_proj)

    def _mark_complete(self):
        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        if db and user:
            db.complete_chapter(user.get("id", 1), self.chapter_id)
            if hasattr(self.controller, "show_toast"):
                self.controller.show_toast(f"🎉 Chapter {self.chapter_id} Completed! +150 XP & +30 Coins Awarded!")
            self.controller.refresh_user_state()
            self.controller.show_page("chapters")
