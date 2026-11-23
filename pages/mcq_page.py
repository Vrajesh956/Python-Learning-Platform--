"""
Practice Test & MCQ Exam Hub for PyMaster AI.
Allows custom configuration of Question Count (10 to 50), Time Limit (1m to 30m / Unlimited), and Topic Focus.
Integrates 50+ Comprehensive Python Questions with live countdown timer and automated XP rewards.
"""

import time
import threading
import customtkinter as ctk
from utils.theme import Theme
from utils.quiz_questions import PYTHON_TOPICS, get_questions_by_topic_and_count

class MCQPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        # Test Configuration State
        self.selected_count = 30
        self.selected_duration_mins = 15  # 15 minutes default
        self.selected_topic = "All Topics (Comprehensive Exam)"

        # Exam Execution State
        self.time_left = 900
        self.is_timer_running = False
        self.quiz_items = []
        self.mcq_vars = {}
        self.explanation_lbls = {}
        self.is_exam_submitted = False

        self._show_config_view()

    # --------------------------------------------------------------------------
    # 1. TEST CONFIGURATION & SETUP VIEW
    # --------------------------------------------------------------------------
    def _show_config_view(self):
        self.is_timer_running = False
        for child in self.winfo_children():
            child.destroy()

        # Header
        header = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, height=65, corner_radius=0)
        header.pack(fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(header, text="❓ Python Mastery Practice Test & MCQ Exam Hub", font=(Theme.FONT_FAMILY, 20, "bold"), text_color=Theme.TEXT_MAIN).pack(side="left", padx=20)
        
        # Main Scrollable Setup Frame
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=30, pady=20)

        # Welcome / Intro Card
        intro_card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_SURFACE, corner_radius=18, border_width=1, border_color=Theme.BORDER_GLOW)
        intro_card.pack(fill="x", pady=(0, 20))

        intro_inner = ctk.CTkFrame(intro_card, fg_color="transparent")
        intro_inner.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(intro_inner, text="🎯 Customized Python Practice Exam Generator", font=Theme.header_font(), text_color=Theme.PRIMARY_LIGHT).pack(anchor="w")
        ctk.CTkLabel(intro_inner, text="Select your desired number of questions (up to 50), test timer duration, and topic focus below to generate your personalized exam.", font=Theme.body_font(), text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(4, 0))

        # --- OPTION 1: QUESTION COUNT SELECTOR ---
        q_card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_SURFACE, corner_radius=16, border_width=1, border_color=Theme.BORDER_COLOR)
        q_card.pack(fill="x", pady=(0, 16))

        q_inner = ctk.CTkFrame(q_card, fg_color="transparent")
        q_inner.pack(fill="both", expand=True, padx=20, pady=16)

        ctk.CTkLabel(q_inner, text="📋 Step 1: Select Number of Questions", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(0, 10))

        q_pills_frame = ctk.CTkFrame(q_inner, fg_color="transparent")
        q_pills_frame.pack(fill="x")

        self.q_buttons = {}
        counts = [10, 20, 30, 40, 50]
        for c_val in counts:
            btn = ctk.CTkButton(
                q_pills_frame,
                text=f"{c_val} Questions" if c_val < 50 else "50 Questions (Full Exam)",
                font=Theme.get_font(12, "bold"),
                fg_color=Theme.PRIMARY if c_val == self.selected_count else Theme.DARK_CARD,
                hover_color=Theme.PRIMARY_HOVER,
                text_color="#FFFFFF" if c_val == self.selected_count else Theme.TEXT_MAIN,
                border_width=1,
                border_color=Theme.PRIMARY if c_val == self.selected_count else Theme.BORDER_COLOR,
                corner_radius=12,
                height=38,
                command=lambda val=c_val: self._select_question_count(val)
            )
            btn.pack(side="left", padx=4, pady=2)
            self.q_buttons[c_val] = btn

        # --- OPTION 2: TEST TIMER / DURATION SELECTOR ---
        t_card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_SURFACE, corner_radius=16, border_width=1, border_color=Theme.BORDER_COLOR)
        t_card.pack(fill="x", pady=(0, 16))

        t_inner = ctk.CTkFrame(t_card, fg_color="transparent")
        t_inner.pack(fill="both", expand=True, padx=20, pady=16)

        ctk.CTkLabel(t_inner, text="⏱️ Step 2: Select Test Duration (Time Limit)", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(0, 10))

        t_pills_frame = ctk.CTkFrame(t_inner, fg_color="transparent")
        t_pills_frame.pack(fill="x")

        self.t_buttons = {}
        durations = [
            (1, "1 Min"),
            (5, "5 Mins"),
            (10, "10 Mins"),
            (15, "15 Mins"),
            (20, "20 Mins"),
            (30, "30 Mins"),
            (0, "Unlimited (No Timer)")
        ]

        # 2 Rows layout for duration buttons so "Unlimited (No Timer)" fits perfectly
        t_row1 = ctk.CTkFrame(t_pills_frame, fg_color="transparent")
        t_row1.pack(fill="x", pady=(0, 6))

        t_row2 = ctk.CTkFrame(t_pills_frame, fg_color="transparent")
        t_row2.pack(fill="x")

        for idx, (d_val, d_label) in enumerate(durations):
            target_row = t_row1 if idx < 4 else t_row2
            btn = ctk.CTkButton(
                target_row,
                text=d_label,
                font=Theme.get_font(12, "bold"),
                fg_color=Theme.SECONDARY if d_val == self.selected_duration_mins else Theme.DARK_CARD,
                hover_color=Theme.SECONDARY_HOVER,
                text_color="#FFFFFF" if d_val == self.selected_duration_mins else Theme.TEXT_MAIN,
                border_width=1,
                border_color=Theme.SECONDARY if d_val == self.selected_duration_mins else Theme.BORDER_COLOR,
                corner_radius=12,
                height=38,
                command=lambda val=d_val: self._select_timer_duration(val)
            )
            btn.pack(side="left", padx=4, pady=2)
            self.t_buttons[d_val] = btn

        # --- OPTION 3: TOPIC SELECTION ---
        top_card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_SURFACE, corner_radius=16, border_width=1, border_color=Theme.BORDER_COLOR)
        top_card.pack(fill="x", pady=(0, 20))

        top_inner = ctk.CTkFrame(top_card, fg_color="transparent")
        top_inner.pack(fill="both", expand=True, padx=20, pady=16)

        ctk.CTkLabel(top_inner, text="🎯 Step 3: Select Python Topic Focus", font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(0, 10))

        self.topic_dropdown = ctk.CTkOptionMenu(
            top_inner,
            values=PYTHON_TOPICS,
            font=Theme.body_font(),
            dropdown_font=Theme.body_font(),
            fg_color=Theme.DARK_CARD,
            text_color=Theme.TEXT_MAIN,
            dropdown_text_color=Theme.TEXT_MAIN,
            dropdown_fg_color=Theme.DARK_CARD,
            button_color=Theme.PRIMARY,
            button_hover_color=Theme.PRIMARY_HOVER,
            corner_radius=12,
            height=38,
            width=420,
            command=self._on_topic_change
        )
        self.topic_dropdown.pack(anchor="w")
        self.topic_dropdown.set(self.selected_topic)


        # --- START PRACTICE TEST CTA BUTTON ---
        start_box = ctk.CTkFrame(scroll, fg_color="transparent")
        start_box.pack(fill="x", pady=10)

        self.summary_badge = ctk.CTkLabel(
            start_box,
            text=self._get_summary_text(),
            font=Theme.subtitle_font(),
            text_color=Theme.PRIMARY_LIGHT
        )
        self.summary_badge.pack(anchor="center", pady=(0, 10))

        start_btn = ctk.CTkButton(
            start_box,
            text="▶ START PRACTICE TEST NOW",
            font=(Theme.FONT_FAMILY, 15, "bold"),
            fg_color=Theme.PRIMARY,
            hover_color=Theme.PRIMARY_HOVER,
            text_color="#FFFFFF",
            corner_radius=16,
            height=50,
            width=320,
            command=self._start_test
        )
        start_btn.pack(anchor="center")

    def _select_question_count(self, count):
        self.selected_count = count
        for val, btn in self.q_buttons.items():
            is_sel = (val == count)
            btn.configure(
                fg_color=Theme.PRIMARY if is_sel else Theme.DARK_CARD,
                text_color="#FFFFFF" if is_sel else Theme.TEXT_MAIN,
                border_color=Theme.PRIMARY if is_sel else Theme.BORDER_COLOR
            )
        self.summary_badge.configure(text=self._get_summary_text())

    def _select_timer_duration(self, duration_mins):
        self.selected_duration_mins = duration_mins
        for val, btn in self.t_buttons.items():
            is_sel = (val == duration_mins)
            btn.configure(
                fg_color=Theme.SECONDARY if is_sel else Theme.DARK_CARD,
                text_color="#FFFFFF" if is_sel else Theme.TEXT_MAIN,
                border_color=Theme.SECONDARY if is_sel else Theme.BORDER_COLOR
            )
        self.summary_badge.configure(text=self._get_summary_text())

    def _on_topic_change(self, topic_choice):
        self.selected_topic = topic_choice
        self.summary_badge.configure(text=self._get_summary_text())

    def _get_summary_text(self):
        timer_str = f"{self.selected_duration_mins} Mins" if self.selected_duration_mins > 0 else "Unlimited Time"
        return f"📋 Selected: {self.selected_count} Questions  |  ⏱️ Duration: {timer_str}  |  🎯 Topic: {self.selected_topic}"

    # --------------------------------------------------------------------------
    # 2. ACTIVE TEST EXECUTION VIEW
    # --------------------------------------------------------------------------
    def _start_test(self):
        for child in self.winfo_children():
            child.destroy()

        self.is_exam_submitted = False
        self.quiz_items = get_questions_by_topic_and_count(self.selected_topic, self.selected_count)

        # Header with Live Timer
        header = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, height=60, corner_radius=0)
        header.pack(fill="x")

        ctk.CTkLabel(header, text=f"❓ Python MCQ Exam ({len(self.quiz_items)} Questions)", font=(Theme.FONT_FAMILY, 18, "bold"), text_color=Theme.TEXT_MAIN).pack(side="left", padx=20)

        # Config / Back Button
        cfg_btn = ctk.CTkButton(
            header,
            text="⚙️ Test Options",
            font=Theme.small_font(),
            fg_color=Theme.DARK_CARD,
            hover_color=Theme.DARK_CARD_HOVER,
            width=110,
            height=30,
            command=self._show_config_view
        )
        cfg_btn.pack(side="right", padx=15)

        initial_timer_str = f"⏱️ Time Left: {self.selected_duration_mins:02d}:00" if self.selected_duration_mins > 0 else "⏱️ Time: Unlimited"
        self.timer_lbl = ctk.CTkLabel(header, text=initial_timer_str, font=Theme.title_font(), text_color=Theme.WARNING)
        self.timer_lbl.pack(side="right", padx=15)

        # Scrollable Questions Area
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=15)

        self.mcq_vars = {}
        self.explanation_lbls = {}

        for idx, q_item in enumerate(self.quiz_items):
            card = ctk.CTkFrame(scroll, fg_color=Theme.DARK_SURFACE, corner_radius=16, border_width=1, border_color=Theme.BORDER_COLOR)
            card.pack(fill="x", pady=10)

            card_inner = ctk.CTkFrame(card, fg_color="transparent")
            card_inner.pack(fill="both", expand=True, padx=18, pady=16)

            # Question Header
            q_top = ctk.CTkFrame(card_inner, fg_color="transparent")
            q_top.pack(fill="x", pady=(0, 6))

            ctk.CTkLabel(q_top, text=f"Q{idx+1} of {len(self.quiz_items)}", font=Theme.get_font(11, "bold"), text_color=Theme.SECONDARY, fg_color="#0F2630", corner_radius=8, padx=8, pady=2).pack(side="left")
            ctk.CTkLabel(q_top, text=f"Topic: {q_item.get('topic', 'General')}", font=Theme.small_font(), text_color=Theme.TEXT_MUTED).pack(side="right")

            ctk.CTkLabel(card_inner, text=q_item['q'], font=Theme.subtitle_font(), text_color=Theme.TEXT_MAIN, wraplength=650, justify="left").pack(anchor="w", pady=(4, 10))

            var = ctk.IntVar(value=-1)
            self.mcq_vars[idx] = (var, q_item)

            for opt_idx, opt_text in enumerate(q_item["options"]):
                rb = ctk.CTkRadioButton(
                    card_inner, 
                    text=opt_text, 
                    value=opt_idx, 
                    variable=var, 
                    font=Theme.body_font(), 
                    text_color=Theme.TEXT_MUTED,
                    fg_color=Theme.PRIMARY
                )
                rb.pack(anchor="w", pady=4, padx=10)

            exp_lbl = ctk.CTkLabel(card_inner, text="", font=Theme.small_font(), text_color=Theme.PRIMARY_LIGHT, wraplength=650, justify="left")
            exp_lbl.pack(anchor="w", pady=(8, 0))
            self.explanation_lbls[idx] = exp_lbl

        # Footer Action Bar
        footer = ctk.CTkFrame(self, fg_color="transparent")
        footer.pack(fill="x", padx=20, pady=(0, 20))

        self.status_lbl = ctk.CTkLabel(footer, text="", font=Theme.subtitle_font())
        self.status_lbl.pack(side="left", padx=10)

        sub_btn = ctk.CTkButton(
            footer, 
            text="🏆 Submit Practice Test & Calculate XP", 
            font=Theme.subtitle_font(), 
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER,
            corner_radius=14,
            height=42,
            width=260,
            command=self._submit_quiz
        )
        sub_btn.pack(side="right")

        # Start timer if duration is set (> 0 mins)
        if self.selected_duration_mins > 0:
            self.time_left = self.selected_duration_mins * 60
            self._start_timer()

    def _start_timer(self):
        self.is_timer_running = True

        def _clock():
            while self.time_left > 0 and self.is_timer_running:
                time.sleep(1)
                self.time_left -= 1
                mins = self.time_left // 60
                secs = self.time_left % 60
                try:
                    self.after(0, lambda m=mins, s=secs: self.timer_lbl.configure(text=f"⏱️ Time Left: {m:02d}:{s:02d}"))
                except Exception:
                    break
            if self.time_left == 0 and self.is_timer_running and not self.is_exam_submitted:
                self.after(0, self._submit_quiz)

        t = threading.Thread(target=_clock, daemon=True)
        t.start()

    def _submit_quiz(self):
        if self.is_exam_submitted:
            return

        self.is_exam_submitted = True
        self.is_timer_running = False
        score = 0
        total = len(self.mcq_vars)

        for idx, (var, q_item) in self.mcq_vars.items():
            correct_idx = q_item["answer"]
            user_choice = var.get()

            if user_choice == correct_idx:
                score += 1
                self.explanation_lbls[idx].configure(text=f"✅ Correct! {q_item['explanation']}", text_color=Theme.SUCCESS)
            else:
                correct_text = q_item["options"][correct_idx]
                self.explanation_lbls[idx].configure(text=f"❌ Incorrect. Correct Answer: {correct_text}. ({q_item['explanation']})", text_color=Theme.ERROR)

        pct = int((score / total) * 100) if total > 0 else 0
        self.status_lbl.configure(text=f"Final Score: {score}/{total} ({pct}%)", text_color=Theme.SUCCESS if pct >= 70 else Theme.WARNING)

        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}

        if db and user and pct >= 70:
            xp_reward = score * 20
            coins_reward = score * 5
            db.add_user_rewards(user.get("id", 1), xp_reward, coins_reward)
            if hasattr(self.controller, "show_toast"):
                self.controller.show_toast(f"🎉 Practice Exam Passed! Earned +{xp_reward} XP and +{coins_reward} Coins!")
            self.controller.refresh_user_state()

