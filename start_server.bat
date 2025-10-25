@echo off
echo ================================
echo Hospital Resource Optimization
echo ================================
echo.
echo Starting Flask server...
echo.

REM Activate virtual environment
call hospital_env\Scripts\activate.bat

REM Check if .env exists
if not exist .env (
    echo ERROR: .env file not found!
    echo Please copy env_template.txt to .env and configure it.
    pause
    exit /b 1
)

REM Check if database is initialized
echo Checking database...

REM Start Flask application
python app.py

pause

