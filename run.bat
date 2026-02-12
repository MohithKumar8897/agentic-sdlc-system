@echo off
echo ========================================
echo Agentic SDLC System
echo ========================================
echo.

REM Check if .env exists
if not exist .env (
    echo ERROR: .env file not found!
    echo Please copy .env.example to .env and add your Google API key
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install/upgrade dependencies
echo Installing dependencies...
pip install -r requirements.txt
echo.

REM Run the application
echo Starting SDLC System...
echo.
python main.py %*

REM Deactivate virtual environment
deactivate

pause

@REM 
