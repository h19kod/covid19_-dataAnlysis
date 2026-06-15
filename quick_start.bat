@echo off
chcp 65001 >nul
title COVID-19 Analysis - Quick Start
echo.
echo ╔════════════════════════════════════════════════════════════════════╗
echo ║           COVID-19 Data Analysis Project                           ║
echo ║           مشروع تحليل بيانات COVID-19                             ║
echo ╚════════════════════════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo [1/4] Checking Python version...
python --version
echo.

REM Install requirements if not already installed
echo [2/4] Installing requirements (if needed)...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created
)

call venv\Scripts\activate.bat
pip install -q -r requirements.txt
echo Requirements installed
echo.

REM Create necessary directories
echo [3/4] Setting up directories...
if not exist "raw_data" mkdir raw_data
if not exist "processed_data" mkdir processed_data
if not exist "reports\figures" mkdir reports\figures
if not exist "logs" mkdir logs
echo Directories ready
echo.

REM Run the pipeline
echo [4/4] Running analysis pipeline...
echo.
python main.py --run-all

echo.
echo ════════════════════════════════════════════════════════════════════
echo Analysis complete! Check reports/ folder for results.
echo انتهى التحليل! تحقق من مجلد reports/ للنتائج.
echo ════════════════════════════════════════════════════════════════════
echo.
pause
