@echo off
REM Start Backend Server on Port 8002

echo ========================================
echo Starting AI Mental Health Companion
echo ========================================
echo.

cd /d "%~dp0"
cd backend

echo Running backend on port 8002...
echo.

call .\venv\Scripts\activate.bat
python run_server.py

pause
