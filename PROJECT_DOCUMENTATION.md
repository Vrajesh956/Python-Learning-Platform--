# PyMaster AI — Full Project Documentation

## 1. Project Overview

**PyMaster AI** is a modular, object-oriented desktop GUI application built with **Python** and **CustomTkinter**.  
It provides an interactive Python learning environment featuring onboarding/authentication, a gamified dashboard (XP, PyCoins, daily streak, badges), 16 curriculum chapters with videos and rich notes, flashcards, timed MCQ quizzes, coding practice, a Python IDE, mini projects, an AI coding assistant, a reward shop, PDF certificate generation, and theme switching (**Dark Theme** / **Calm Light Theme**).

---

## 2. How to Share & Run on Any Computer

1. Share `PyMaster_AI_Desktop.zip` with anyone.
2. The recipient extracts the ZIP archive to any folder.
3. Requirement on their PC: **Python 3.10+** installed (with `pip`).
4. Ways to launch the UI/UX:
   - **Windows One-Click:** Double-click `run.bat` (auto-creates `.venv`, installs dependencies from `requirements.txt`, and launches `main.py`).
   - **Windows Terminal:**
     ```cmd
     cd path\to\extracted\folder
     python main.py
     ```
     *(If required packages like `customtkinter`, `pillow`, `reportlab`, or `requests` are missing, `main.py` detects them and runs `pip install -r requirements.txt` automatically.)*
   - **macOS / Linux Terminal:**
     ```bash
     cd path/to/extracted/folder
     chmod +x run.sh
     ./run.sh
     ```

---

## 3. Complete Directory & File Reference

### Root Files
| File | Purpose |
| :--- | :--- |
| `main.py` | Portable entry point. Sets working directory to project root, checks/installs required dependencies, and launches `PyMasterApp`. |
| `app.py` | Main `PyMasterApp(ctk.CTk)` controller, window configuration (`1280x800`), page router (`show_page`), session check, toast notifications, and theme switching. |
| `database.py` | SQLite persistence layer (`database/pymaster.db`), auto-creating tables and the default demo account (`alex` / `password123`) on fresh setup. |
| `requirements.txt` | Python dependencies (`customtkinter`, `pillow`, `reportlab`, `requests`, `groq`, `python-vlc`). |
| `run.bat` | Windows batch launcher that sets up `.venv`, installs requirements, and starts `main.py`. |
| `run.sh` | macOS/Linux bash launcher that sets up `.venv`, installs requirements, and starts `main.py`. |
| `README.md` | Quick-start guide for end users opening the shared project. |
| `PROJECT_DOCUMENTATION.md` | Full project architecture and file inventory document. |

### `components/` — Reusable UI Widgets
| File | Purpose |
| :--- | :--- |
| `components/widgets.py` | Defines `Sidebar` (15 navigation items + Logout) and `ProgressRing` (canvas-based circular progress indicator). |
| `components/sidebar.py` | Standalone sidebar navigation component. |
| `components/header.py` | Top bar displaying page title, search bar, streak/XP/PyCoins pills, theme toggle button, and user profile menu. |
| `components/progress_ring.py` | Circular progress indicator widget. |
| `components/code_runner.py` | Subprocess-based Python code execution panel used by IDE and coding practice views. |
| `components/flashcard_widget.py` | Interactive flip-card widget for concept review. |
| `components/rich_notes_view.py` | Formatted study notes renderer with code blocks. |
| `components/video_player.py` | `VideoPlayer` widget wrapping `python-vlc` playback controls with graceful fallback when native VLC is unavailable. |

### `pages/` — Application Views
| File | Purpose |
| :--- | :--- |
| `pages/auth_pages.py` | Merged onboarding & auth pages imported by `app.py`: `SplashPage`, `WelcomePage`, `IntroPages`, `LevelSelectPage`, `RegisterPage`, `LoginPage`. |
| `pages/splash_page.py`, `welcome_page.py`, `intro_pages.py`, `level_select_page.py`, `register_page.py`, `login_page.py` | Individual modular onboarding/auth page modules. |
| `pages/dashboard_page.py` | `DashboardPage` with welcome banner, motivational quote hub, XP/PyCoins/streak/chapters cards, progress ring, continue-learning card, and upcoming quiz preview. |
| `pages/chapters_page.py` | `ChaptersPage` listing the 16-chapter curriculum catalog with completion status. |
| `pages/chapter_detail_page.py` | `ChapterDetailPage` showing chapter video player, notes, and chapter actions. |
| `pages/content_pages.py` | Merged content pages imported by `app.py`: `NotesPage`, `FlashcardsPage`, `MiniProjectsPage`, `BadgesPage`. |
| `pages/notes_page.py`, `flashcards_page.py`, `mini_projects_page.py`, `badges_page.py` | Individual modular content page files. |
| `pages/mcq_page.py` | `MCQPage` interactive quiz runner with question count, timer, topic filters, explanations, and score summary. |
| `pages/coding_practice_page.py` | `CodingPracticePage` with Python coding exercises and code execution verification. |
| `pages/code_editor_page.py` | `CodeEditorPage` standalone Python IDE workspace. |
| `pages/library_install_page.py` | `LibraryInstallPage` catalog of Python libraries and installation commands. |
| `pages/ai_assistant_page.py` | `AIAssistantPage` chat UI connected to `AITutorEngine`. |
| `pages/progress_page.py` | `ProgressPage` analytics and completion statistics. |
| `pages/reward_shop_page.py` | `RewardShopPage` where learners spend earned PyCoins. |
| `pages/certificates_page.py` | `CertificatesPage` for unlocking and exporting completion certificates as PDFs. |
| `pages/settings_page.py` | `SettingsPage` for appearance theme switching, profile/API settings, and data management. |

### `utils/` — Data, Logic & Helpers
| File | Purpose |
| :--- | :--- |
| `utils/theme.py` | `Theme` class storing Dark & Calm Light color palettes, fonts, and dynamic theme switching (`Theme.set_theme`). |
| `utils/curriculum_data.py` | Complete 16-chapter Python curriculum data (`CHAPTERS`, `MODULES`, `get_chapter_by_id`). |
| `utils/quiz_questions.py` | `PYTHON_TOPICS` and `get_questions_by_topic_and_count` question bank. |
| `utils/ai_tutor.py` | `AITutorEngine` supporting Groq API (`llama-3.3-70b-versatile`) with built-in offline Python Q&A fallback. |
| `utils/certificate_gen.py` | `generate_pdf_certificate` using `reportlab` to export landscape PDF certificates. |
| `utils/helpers.py` | Password hashing/verification, daily/random motivational quotes, level/XP calculation, and badge evaluation. |

### `assets/` & `database/`
| Folder | Purpose |
| :--- | :--- |
| `assets/videos/` | Chapter lesson videos (`chapter_1.mp4` through `chapter_16.mp4`). |
| `assets/icons/`, `assets/images/` | Asset directories for icons and images. |
| `database/` | Auto-populated with `pymaster.db` on first launch (intentionally omitted from the shareable ZIP so every user starts clean). |

---

## 4. Database Schema (`database.py`)

When `Database()` initializes, it creates the following SQLite tables in `database/pymaster.db`:
- `users`: User profile, credentials hash, learning level, `xp`, `coins`, `daily_streak`, timestamps.
- `sessions`: Remember-me session tokens (`user_id`, `remember_token`, `last_login`).
- `chapter_progress`: Per-user chapter unlock/completion state, video playback position, and MCQ score.
- `chat_history`: Stored AI assistant conversation history per user.
- `coding_attempts`: Saved coding practice submissions and pass/fail status.
- `app_settings`: Key-value store for user configuration (such as optional API keys).
- `reward_purchases`: Items purchased in the PyCoins Reward Shop.
