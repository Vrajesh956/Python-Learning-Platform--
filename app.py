"""
Main PyMaster AI CustomTkinter Application Controller and Page Router.
"""

import os
import sys
import customtkinter as ctk
from utils.theme import Theme
from database import Database

# Import Pages — Onboarding & Auth (merged)
from pages.auth_pages import SplashPage, WelcomePage, IntroPages, LevelSelectPage, RegisterPage, LoginPage

# Import Pages — Main App
from pages.dashboard_page import DashboardPage
from pages.chapters_page import ChaptersPage
from pages.chapter_detail_page import ChapterDetailPage
from pages.mcq_page import MCQPage
from pages.coding_practice_page import CodingPracticePage
from pages.code_editor_page import CodeEditorPage
from pages.library_install_page import LibraryInstallPage
from pages.ai_assistant_page import AIAssistantPage
from pages.progress_page import ProgressPage
from pages.certificates_page import CertificatesPage
from pages.settings_page import SettingsPage
from pages.reward_shop_page import RewardShopPage

# Import Pages — Content (merged)
from pages.content_pages import NotesPage, FlashcardsPage, MiniProjectsPage, BadgesPage

# Import Components
from components.header import Header
from components.widgets import Sidebar

class PyMasterApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Appearance Configuration
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("PyMaster AI - Next-Gen Python Learning Environment")
        self.geometry("1280x800")
        self.minsize(1024, 680)

        # Database Engine
        self.db = Database()
        self.current_user = None
        self.selected_level = "Beginner"
        self.active_page_key = "splash"
        self.active_page_kwargs = {}

        # Main Root Container
        self.container = ctk.CTkFrame(self, fg_color=Theme.DARK_BG)
        self.container.pack(fill="both", expand=True)

        # Layout Split Frames for Authenticated Main Views
        self.main_split = ctk.CTkFrame(self.container, fg_color="transparent")
        self.sidebar = None
        self.header = None
        self.content_area = None

        # Toast overlay frame
        self.toast_frame = None

        # Start with Splash Screen
        self.show_page("splash")

    def show_page(self, page_key: str, **kwargs):
        self.active_page_key = page_key
        self.active_page_kwargs = dict(kwargs)  # remembered so a theme change can re-open the same page

        # Clear container
        for child in self.container.winfo_children():
            child.destroy()

        # Auth / Startup Flow (No Sidebar or Header)
        if page_key in ["splash", "welcome", "intro", "level_select", "register", "login"]:
            page_class_map = {
                "splash": SplashPage,
                "welcome": WelcomePage,
                "intro": IntroPages,
                "level_select": LevelSelectPage,
                "register": RegisterPage,
                "login": LoginPage
            }
            page_cls = page_class_map[page_key]
            view = page_cls(self.container, controller=self, **kwargs)
            view.pack(fill="both", expand=True)
            return

        # Main Application Flow (With Sidebar & Header)
        self.main_split = ctk.CTkFrame(self.container, fg_color="transparent")
        self.main_split.pack(fill="both", expand=True)

        # 1. Left Sidebar
        self.sidebar = Sidebar(self.main_split, controller=self, active_page=page_key)
        self.sidebar.pack(side="left", fill="y")

        # 2. Right Workspace Container
        right_workspace = ctk.CTkFrame(self.main_split, fg_color="transparent")
        right_workspace.pack(side="right", fill="both", expand=True)

        # 3. Top Header
        page_titles = {
            "dashboard": "Dashboard Overview",
            "chapters": "Python Chapters Catalog",
            "notes": "Short Notes & Reference Cards",
            "flashcards": "Interactive Flashcard Deck",
            "mcq": "MCQ Quiz System",
            "coding_practice": "Coding Practice Workspace",
            "code_editor": "Python IDE Editor",
            "library_install": "Library Installation Hub",
            "mini_projects": "Mini Projects Catalog",
            "ai_assistant": "AI Coding Assistant",
            "progress": "Analytics & Statistics",
            "badges": "Badges & Achievements",
            "certificates": "PDF Certificate Generator",
            "settings": "Settings",
            "reward_shop": "PyCoins Reward Shop",
            "chapter_detail": f"Chapter {kwargs.get('chapter_id', 1)} Lesson"
        }
        title_str = page_titles.get(page_key, "PyMaster AI Workspace")
        self.header = Header(right_workspace, controller=self, title=title_str)
        self.header.pack(fill="x")

        # 4. Center Content View
        self.content_area = ctk.CTkFrame(right_workspace, fg_color="transparent")
        self.content_area.pack(fill="both", expand=True)

        app_page_map = {
            "dashboard": DashboardPage,
            "chapters": ChaptersPage,
            "chapter_detail": ChapterDetailPage,
            "notes": NotesPage,
            "flashcards": FlashcardsPage,
            "mcq": MCQPage,
            "coding_practice": CodingPracticePage,
            "code_editor": CodeEditorPage,
            "library_install": LibraryInstallPage,
            "mini_projects": MiniProjectsPage,
            "ai_assistant": AIAssistantPage,
            "progress": ProgressPage,
            "badges": BadgesPage,
            "certificates": CertificatesPage,
            "settings": SettingsPage,
            "reward_shop": RewardShopPage
        }

        page_cls = app_page_map.get(page_key, DashboardPage)
        view = page_cls(self.content_area, controller=self, **kwargs)
        view.pack(fill="both", expand=True)

    def check_session_and_route(self):
        """Checks for remembered session token in SQLite."""
        session_user = self.db.get_remembered_session()
        if session_user:
            self.current_user = session_user
            self.show_page("dashboard")
        else:
            self.show_page("welcome")

    def on_login_success(self, user_dict):
        self.current_user = user_dict
        self.show_page("dashboard")
        self.show_toast(f"👋 Welcome back, {user_dict['name'].split()[0]}!")

    def refresh_user_state(self):
        if self.current_user and self.db:
            updated = self.db.get_user_by_id(self.current_user["id"])
            if updated:
                self.current_user = updated
                if self.header:
                    self.header.update_user_stats(updated.get("xp", 100), updated.get("coins", 50))

    def open_chapter(self, chapter_id: int):
        self.show_page("chapter_detail", chapter_id=chapter_id)

    def navigate_search(self, query: str):
        self.show_page("ai_assistant")

    def set_selected_level(self, level_str: str):
        self.selected_level = level_str

    def logout(self):
        if self.current_user:
            self.db.clear_remembered_session(self.current_user["id"])
        self.current_user = None
        self.show_page("login")

    def change_theme(self, theme_choice=None):
        if theme_choice is None:
            # Toggle to the other theme
            theme_choice = "Calm Light Theme" if Theme.current_theme == "Dark Theme" else "Dark Theme"
        
        Theme.set_theme(theme_choice)
        # Refresh current active page to apply colors across all widgets
        if hasattr(self, "active_page_key"):
            self.show_page(self.active_page_key, **getattr(self, "active_page_kwargs", {}))

    def show_toast(self, message: str):
        if self.toast_frame:
            try:
                self.toast_frame.destroy()
            except Exception:
                pass

        toast = ctk.CTkFrame(self, fg_color=Theme.PRIMARY, corner_radius=20)
        toast.place(relx=0.5, rely=0.08, anchor="center")
        self.toast_frame = toast

        lbl = ctk.CTkLabel(toast, text=message, font=Theme.subtitle_font(), text_color="#FFFFFF")
        lbl.pack(padx=18, pady=8)

        def _hide():
            # Only remove THIS toast; a newer toast must not be hidden by an older timer.
            try:
                toast.destroy()
            except Exception:
                pass
            if self.toast_frame is toast:
                self.toast_frame = None

        # Hide toast after 3.5 seconds
        self.after(3500, _hide)

if __name__ == "__main__":
    app = PyMasterApp()
    app.mainloop()
