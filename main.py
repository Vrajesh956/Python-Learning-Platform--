"""
PyMaster AI Desktop Application - Main Entry Point.
Executes the CustomTkinter GUI application.
"""

import sys
import os

# Add root folder to sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import PyMasterApp

def main():
    app = PyMasterApp()
    app.mainloop()

if __name__ == "__main__":
    main()
