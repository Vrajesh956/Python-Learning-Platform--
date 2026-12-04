@echo off
title PyMaster AI - Terminal & GUI Launcher
cd /d "%~dp0"

echo ==========================================
echo    PyMaster AI - Desktop Launcher
echo ==========================================

:: Detect Python command (python or py)
set "PY_CMD="
where python >nul 2>nul
if %errorlevel%==0 (
    set "PY_CMD=python"
) else (
    where py >nul 2>nul
    if %errorlevel%==0 (
        set "PY_CMD=py"
    )
)

if "%PY_CMD%"=="" (
    echo [ERROR] Python 3 is not installed or not in PATH.
    echo Download Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

:: Create isolated virtual environment on first run if needed
if not exist ".venv\Scripts\python.exe" (
    echo [Setup] Creating virtual environment ^(.venv^)...
    %PY_CMD% -m venv .venv
    if errorlevel 1 (
        echo [Warning] Could not create .venv, falling back to system Python...
        goto :run_system
    )
    echo [Setup] Installing required UI/UX packages...
    ".venv\Scripts\python.exe" -m pip install --upgrade pip
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
)

echo [Launch] Starting PyMaster AI GUI...
".venv\Scripts\python.exe" main.py
if errorlevel 1 (
    echo.
    echo [ERROR] Application exited with an error.
    pause
)
exit /b 0

:run_system
%PY_CMD% -m pip install -r requirements.txt
%PY_CMD% main.py
if errorlevel 1 pause
