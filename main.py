"""
PyMaster AI Desktop Application - Portable Terminal Entry Point.
Run from terminal: python main.py
"""

import importlib.util
import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Ensure imports and relative asset/database paths work from any terminal directory
os.chdir(BASE_DIR)
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

REQUIRED_MODULES = {
    "customtkinter": "customtkinter",
    "PIL": "pillow",
    "reportlab": "reportlab",
    "requests": "requests",
}


def ensure_dependencies():
    """Checks required packages and installs from requirements.txt if missing."""
    missing = [
        pkg for mod, pkg in REQUIRED_MODULES.items()
        if importlib.util.find_spec(mod) is None
    ]
    if not missing:
        return

    req_file = os.path.join(BASE_DIR, "requirements.txt")
    print("[PyMaster AI] Missing required packages:", ", ".join(missing))
    print("[PyMaster AI] Installing dependencies from requirements.txt...")
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "-r", req_file]
        )
        print("[PyMaster AI] Dependencies installed successfully!\n")
    except subprocess.CalledProcessError as exc:
        print(f"\n[ERROR] Automatic installation failed (exit code {exc.returncode}).")
        print(f"Please run manually in terminal:\n  pip install -r \"{req_file}\"")
        sys.exit(1)


def main():
    print("==========================================")
    print("   PyMaster AI - Desktop Learning Hub     ")
    print("==========================================")
    ensure_dependencies()

    from app import PyMasterApp

    print("[PyMaster AI] Launching GUI window...")
    app = PyMasterApp()
    app.mainloop()


if __name__ == "__main__":
    main()
