"""
Sidebar navigation menu component with category headers and active button highlighting.
"""

import customtkinter as ctk
from utils.theme import Theme

NAV_ITEMS = [
    ("dashboard", "📊", "Dashboard"),
    ("chapters", "📚", "Course Chapters"),
    ("notes", "📝", "Short Notes"),
    ("flashcards", "🎴", "Flashcards"),
    ("mcq", "❓", "MCQ Quizzes"),
    ("coding_practice", "💻", "Coding Practice"),
    ("code_editor", "⚡", "Python IDE"),
    ("library_install", "📦", "Library Installer"),
    ("mini_projects", "🚀", "Mini Projects"),
    ("ai_assistant", "🤖", "AI Assistant"),
    ("progress", "📈", "Progress & Stats"),
    ("badges", "🏆", "Badges & Ranks"),
    ("reward_shop", "🛒", "Reward Shop"),
    ("certificates", "📜", "Certificates"),
    ("settings", "⚙️", "Settings"),
]

class Sidebar(ctk.CTkFrame):
    def __init__(self, parent, controller, active_page="dashboard", **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_SURFACE, width=220, corner_radius=0, **kwargs)
        self.controller = controller
        self.active_page = active_page
        self.pack_propagate(False)
        self.buttons = {}

        # Brand Header (Python Logo & Title, No Edition text)
        brand_frame = ctk.CTkFrame(self, fg_color="transparent")
        brand_frame.pack(fill="x", padx=15, pady=(20, 15))

        logo_icon = ctk.CTkLabel(brand_frame, text="🐍", font=("Segoe UI", 26))
        logo_icon.pack(side="left", padx=(0, 10))

        ctk.CTkLabel(brand_frame, text="PyMaster AI", font=Theme.title_font(), text_color=Theme.PRIMARY_LIGHT).pack(side="left", anchor="center")

        # Separator Line
        sep = ctk.CTkFrame(self, fg_color=Theme.BORDER_COLOR, height=1)
        sep.pack(fill="x", padx=15, pady=(0, 10))

        # Nav items container (scrollable)
        self.nav_scroll = ctk.CTkScrollableFrame(self, fg_color="transparent", corner_radius=0)
        self.nav_scroll.pack(fill="both", expand=True, padx=5)

        for page_key, icon, label in NAV_ITEMS:
            is_active = (page_key == self.active_page)
            
            btn = ctk.CTkButton(
                self.nav_scroll,
                text=f"  {icon}  {label}",
                font=Theme.get_font(12, "bold" if is_active else "normal"),
                anchor="w",
                fg_color=Theme.PRIMARY if is_active else "transparent",
                text_color=Theme.TEXT_MAIN if is_active else Theme.TEXT_MUTED,
                hover_color=Theme.PRIMARY_HOVER if is_active else Theme.DARK_CARD_HOVER,
                corner_radius=10,
                height=38,
                command=lambda pk=page_key: self._on_navigate(pk)
            )
            btn.pack(fill="x", pady=2)
            self.buttons[page_key] = btn

        # Bottom Logout Button
        logout_btn = ctk.CTkButton(
            self,
            text="  🚪  Logout",
            font=Theme.get_font(12, "bold"),
            anchor="w",
            fg_color="transparent",
            text_color=Theme.ERROR,
            hover_color="#3A1E22",
            corner_radius=10,
            height=38,
            command=self._on_logout
        )
        logout_btn.pack(fill="x", padx=10, pady=15, side="bottom")

    def set_active(self, page_key):
        self.active_page = page_key
        for pk, btn in self.buttons.items():
            is_active = (pk == page_key)
            btn.configure(
                fg_color=Theme.PRIMARY if is_active else "transparent",
                text_color=Theme.TEXT_MAIN if is_active else Theme.TEXT_MUTED,
                font=Theme.get_font(12, "bold" if is_active else "normal")
            )

    def _on_navigate(self, page_key):
        if hasattr(self.controller, "show_page"):
            self.controller.show_page(page_key)

    def _on_logout(self):
        if hasattr(self.controller, "logout"):
            self.controller.logout()
