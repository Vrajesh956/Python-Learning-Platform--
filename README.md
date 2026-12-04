# PyMaster AI — Desktop Python Learning Environment

A standalone **Python CustomTkinter desktop GUI application** (no website/browser required).  
Designed to run cleanly from the terminal or via one-click launcher on any Windows, macOS, or Linux machine after extracting the ZIP.

---

## Quick Start (Terminal)

### Windows
1. Extract the ZIP folder.
2. Open **Command Prompt** or **PowerShell** inside the extracted folder (or double-click `run.bat`).
3. Run:
   ```cmd
   python main.py
   ```
   *(Or double-click `run.bat` — it automatically creates `.venv`, installs packages from `requirements.txt`, and opens the GUI.)*

### macOS / Linux
```bash
chmod +x run.sh
./run.sh
```
Or run directly in terminal:
```bash
python3 -m pip install -r requirements.txt
python3 main.py
```

---

## Demo Account (First Launch)

When the app runs for the first time on a new computer, `database.py` automatically creates a fresh local SQLite database (`database/pymaster.db`) with a demo account and auto-logs in:

- **Username:** `alex`
- **Email:** `alex@pymaster.ai`
- **Password:** `password123`

You can also log out from the sidebar and register your own local profile.

---

## Optional Features

- **Groq AI Tutor (`pages/ai_assistant_page.py`, `utils/ai_tutor.py`)**: Works offline using built-in Python explanations, or connects to Groq (`llama-3.3-70b-versatile`) if you set `GROQ_API_KEY` or enter an API key in Settings.
- **Video Player (`components/video_player.py`)**: Uses `python-vlc` if VLC Media Player is installed on the machine, with an automatic built-in fallback view if VLC is not installed.

---

## Full Documentation

See [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md) for the complete file-by-file documentation, architecture overview, and database schema.
