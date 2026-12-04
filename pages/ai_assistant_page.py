"""
ChatGPT style AI Assistant Page with Groq (Llama 3.3 70B), ChatGPT typography (Segoe UI + Consolas monospace code blocks), and persistent SQLite chat history.
"""

import re
import customtkinter as ctk
from utils.theme import Theme
from utils.ai_tutor import AITutorEngine

class AIAssistantPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller

        self._build_ui()
        self._load_chat_history()
        self._update_ai_mode_badge()

    def _build_ui(self):
        # Header Toolbar
        header = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, height=55, corner_radius=0)
        header.pack(fill="x")

        ctk.CTkLabel(header, text="🤖 PyMaster ChatGPT AI Assistant", font=("Segoe UI", 20, "bold"), text_color=Theme.TEXT_MAIN).pack(side="left", padx=20)

        # AI Mode Badge Indicator
        self.mode_badge = ctk.CTkLabel(header, text="🟡 Offline Mode", font=("Segoe UI", 11, "normal"), text_color=Theme.WARNING, fg_color=Theme.DARK_CARD, corner_radius=10, padx=10, pady=3)
        self.mode_badge.pack(side="left", padx=10)

        # Action helpers
        api_key_btn = ctk.CTkButton(header, text="⚡ Set Groq API Key", width=140, height=32, font=("Segoe UI", 12, "bold"), fg_color=Theme.PRIMARY, hover_color=Theme.PRIMARY_HOVER, command=self._set_api_key_dialog)
        api_key_btn.pack(side="right", padx=5)

        explain_btn = ctk.CTkButton(header, text="📖 Explain Code", width=120, height=32, font=("Segoe UI", 12, "normal"), fg_color=Theme.DARK_CARD, command=self._explain_action)
        explain_btn.pack(side="right", padx=5)

        debug_btn = ctk.CTkButton(header, text="🛠️ Debug Code", width=110, height=32, font=("Segoe UI", 12, "normal"), fg_color=Theme.DARK_CARD, command=self._debug_action)
        debug_btn.pack(side="right", padx=5)

        clear_btn = ctk.CTkButton(header, text="🗑️ Clear Chat", width=100, height=32, font=("Segoe UI", 12, "normal"), fg_color="transparent", text_color=Theme.ERROR, command=self._clear_chat)
        clear_btn.pack(side="right", padx=5)

        # Chat Messages Scroll Area
        self.chat_scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.chat_scroll.pack(fill="both", expand=True, padx=20, pady=15)

        # Bottom Prompt Message Bar
        prompt_bar = ctk.CTkFrame(self, fg_color=Theme.DARK_SURFACE, height=65, corner_radius=16)
        prompt_bar.pack(fill="x", padx=20, pady=(0, 20))

        self.msg_entry = ctk.CTkEntry(
            prompt_bar, 
            placeholder_text="Ask any Python question or paste code here...", 
            font=("Segoe UI", 13, "normal"),
            fg_color=Theme.DARK_CARD, 
            border_width=1, 
            border_color=Theme.BORDER_COLOR, 
            height=42,
            text_color=Theme.TEXT_MAIN
        )
        self.msg_entry.pack(side="left", fill="x", expand=True, padx=(15, 10), pady=10)
        self.msg_entry.bind("<Return>", lambda e: self._send_message())

        send_btn = ctk.CTkButton(
            prompt_bar, 
            text="Send ➔", 
            width=90, 
            height=42, 
            font=("Segoe UI", 13, "bold"),
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER, 
            corner_radius=12,
            command=self._send_message
        )
        send_btn.pack(side="right", padx=(0, 15), pady=10)

    def _update_ai_mode_badge(self):
        db = getattr(self.controller, "db", None)
        key = AITutorEngine.get_api_key(db)
        if key:
            self.mode_badge.configure(text="⚡ Groq AI (Llama 3.3)", text_color=Theme.SUCCESS)
        else:
            self.mode_badge.configure(text="🟡 Offline Engine Mode", text_color=Theme.WARNING)

    def _set_api_key_dialog(self):
        db = getattr(self.controller, "db", None)
        dialog = ctk.CTkInputDialog(
            text="Enter your Groq API Key (gsk_...):\n(Get your free key at https://console.groq.com/keys)", 
            title="⚡ Groq AI Setup"
        )
        key = dialog.get_input()
        if key is not None:
            key_str = key.strip()
            if db:
                db.set_setting("groq_api_key", key_str)
            AITutorEngine.set_api_key(key_str)
            self._update_ai_mode_badge()
            if hasattr(self.controller, "show_toast"):
                if key_str:
                    self.controller.show_toast("⚡ Groq API Key Saved Successfully!")
                else:
                    self.controller.show_toast("ℹ️ Switched to Offline Engine Mode")

    def _load_chat_history(self):
        for child in self.chat_scroll.winfo_children():
            child.destroy()

        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        user_id = user.get("id", 1)

        history = db.get_chat_history(user_id) if db else []

        if not history:
            # ChatGPT Welcome Message
            welcome_msg = (
                "Hello! I am your **ChatGPT PyMaster AI Tutor** powered by **Groq & Llama 3.3 70B**. ⚡🐍\n"
                "I can answer any Python question, explain complex algorithms line-by-line, and debug code errors instantly!\n\n"
                "Try asking: *'How do I build a REST API in Python?'* or click **Explain Code** above."
            )
            self._render_message_bubble("assistant", welcome_msg)
        else:
            for item in history:
                self._render_message_bubble(item["sender"], item["message"])

    def _render_message_bubble(self, sender, text):
        is_user = (sender == "user")
        
        row_frame = ctk.CTkFrame(self.chat_scroll, fg_color="transparent")
        row_frame.pack(fill="x", pady=8)

        align = "right" if is_user else "left"
        bg_color = "#3B3275" if is_user else "#202130"
        border_color = "#5847B5" if is_user else "#2D2E45"

        bubble = ctk.CTkFrame(
            row_frame, 
            fg_color=bg_color, 
            corner_radius=18,
            border_width=1,
            border_color=border_color
        )
        bubble.pack(side=align, padx=12)

        # ChatGPT Sender Label Header
        sender_txt = "👤 You" if is_user else "🤖 ChatGPT AI (Groq)"
        sender_lbl = ctk.CTkLabel(
            bubble, 
            text=sender_txt, 
            font=("Segoe UI", 11, "bold"), 
            text_color="#A29BFE" if is_user else "#00CEC9"
        )
        sender_lbl.pack(anchor="w", padx=16, pady=(12, 4))

        # Render Content Container
        content_frame = ctk.CTkFrame(bubble, fg_color="transparent")
        content_frame.pack(anchor="w", padx=16, pady=(0, 12))

        # Split text into code blocks (```python ... ```) and standard text blocks
        parts = re.split(r'(```[\s\S]*?```)', text)
        for part in parts:
            if not part:
                continue
            if part.startswith("```") and part.endswith("```"):
                lines = part.strip().split('\n')
                first_line = lines[0].replace("```", "").strip()
                lang_name = first_line.upper() if first_line else "PYTHON"
                code_content = "\n".join(lines[1:-1]) if len(lines) > 2 else part.strip("`")

                # ChatGPT Code Block Container
                code_box = ctk.CTkFrame(content_frame, fg_color="#141420", corner_radius=12, border_width=1, border_color="#2A2A3E")
                code_box.pack(fill="x", pady=6)

                # Header bar
                code_hdr = ctk.CTkFrame(code_box, fg_color="#1C1C2C", height=30, corner_radius=10)
                code_hdr.pack(fill="x")
                ctk.CTkLabel(code_hdr, text=f"💻 {lang_name}", font=("Consolas", 11, "bold"), text_color="#A29BFE").pack(side="left", padx=12)

                # Monospace Code Text
                code_lbl = ctk.CTkLabel(
                    code_box, 
                    text=code_content, 
                    font=("Consolas", 12, "normal"), 
                    text_color="#50FA7B", 
                    justify="left",
                    anchor="w"
                )
                code_lbl.pack(anchor="w", padx=14, pady=10)
            else:
                # Regular ChatGPT Body Text
                clean_txt = part.strip()
                if clean_txt:
                    msg_lbl = ctk.CTkLabel(
                        content_frame, 
                        text=clean_txt, 
                        font=("Segoe UI", 13, "normal"), 
                        text_color="#F1F1F6" if is_user else "#E2E2EC", 
                        wraplength=620, 
                        justify="left"
                    )
                    msg_lbl.pack(anchor="w", pady=4)

        # Auto-scroll to bottom
        self.after(50, lambda: self._scroll_to_bottom())

    def _scroll_to_bottom(self):
        try:
            if hasattr(self.chat_scroll, "_parent_canvas"):
                self.chat_scroll._parent_canvas.yview_moveto(1.0)
        except Exception:
            pass

    def _send_message(self):
        text = self.msg_entry.get().strip()
        if not text:
            return

        self.msg_entry.delete(0, "end")

        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        user_id = user.get("id", 1)

        # 1. Add user message
        if db:
            db.add_chat_message(user_id, "user", text)
        self._render_message_bubble("user", text)

        # 2. Generate AI response
        ai_resp = AITutorEngine.answer_query(text, db=db)
        if db:
            db.add_chat_message(user_id, "assistant", ai_resp)
        self._render_message_bubble("assistant", ai_resp)

    def _explain_action(self):
        text = self.msg_entry.get().strip()
        if not text:
            text = "x = 10\nfor i in range(x):\n    print(i * 2)"
        else:
            self.msg_entry.delete(0, "end")

        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        user_id = user.get("id", 1)

        prompt_text = f"📖 Explain this code:\n```python\n{text}\n```"
        if db:
            db.add_chat_message(user_id, "user", prompt_text)
        self._render_message_bubble("user", prompt_text)

        resp = AITutorEngine.explain_code(text, db=db)
        if db:
            db.add_chat_message(user_id, "assistant", resp)
        self._render_message_bubble("assistant", resp)

    def _debug_action(self):
        text = self.msg_entry.get().strip()
        if not text:
            text = "if x = 5:\nprint('hello')"
        else:
            self.msg_entry.delete(0, "end")

        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        user_id = user.get("id", 1)

        prompt_text = f"🛠️ Debug this code:\n```python\n{text}\n```"
        if db:
            db.add_chat_message(user_id, "user", prompt_text)
        self._render_message_bubble("user", prompt_text)

        resp = AITutorEngine.debug_code(text, db=db)
        if db:
            db.add_chat_message(user_id, "assistant", resp)
        self._render_message_bubble("assistant", resp)

    def _clear_chat(self):
        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        if db and user:
            db.clear_chat_history(user.get("id", 1))
        self._load_chat_history()
