@echo off
title URL Security Checker - Start Server
color 0A

echo ================================================
echo        URL Security Checker - Start
echo ================================================
echo.

REM Go to backend folder
echo [1/6] Changing to backend folder...
cd c:\url-checker\backend
if errorlevel 1 (
    echo ERROR: Folder c:\url-checker\backend not found!
    echo.
    echo Please create folder c:\url-checker\backend and place project files there
    pause
    exit /b 1
)
echo OK
echo.

REM Check Python installation
echo [2/6] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo.
    echo Download Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)
python --version
echo OK
echo.

REM Check requirements.txt
echo [3/6] Checking requirements.txt...
if not exist "requirements.txt" (
    echo WARNING: requirements.txt not found!
    echo Creating requirements.txt...
    (
        echo fastapi==0.104.1
        echo uvicorn==0.24.0
        echo jinja2==3.1.2
        echo python-multipart==0.0.6
        echo httpx==0.25.1
        echo python-whois==0.8.0
        echo beautifulsoup4==4.12.2
        echo tldextract==3.6.0
        echo aiofiles==23.2.1
    ) > requirements.txt
    echo requirements.txt created
)
echo OK
echo.

REM Create virtual environment
echo [4/6] Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)
echo OK
echo.

REM Activate virtual environment and install dependencies
echo [5/6] Installing dependencies...
call venv\Scripts\activate.bat
python -m pip install --upgrade pip -q
pip install -r requirements.txt -q
echo OK
echo.

REM Start server and open browser
echo [6/6] Starting server...
echo.
echo ================================================
echo  Server is starting...
echo ================================================
echo.
echo  URL: http://localhost:8000
echo.
echo  Press Ctrl+C to stop the server
echo.
echo ================================================
echo.

REM Open browser after 2 seconds
start http://localhost:8000

REM Run server
python main.py

pause