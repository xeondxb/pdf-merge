@echo off
rem Merge every new PDF in multiple_pdfs\ into one file in single_pdf\ (Windows).
cd /d "%~dp0"
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH: https://www.python.org/downloads/
    pause
    exit /b 1
)
python -c "import pypdf" >nul 2>&1
if errorlevel 1 (
    echo Installing pypdf...
    python -m pip install --quiet -r requirements.txt
)
python merge_pdfs.py
pause
