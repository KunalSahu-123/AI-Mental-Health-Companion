@echo off
REM ============================================================
REM AI Mental Health Companion - All-in-One Startup
REM ============================================================

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║  AI Mental Health Companion - Starting...                  ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Get project root
cd /d "%~dp0"

REM Kill any existing Python processes using the ports
taskkill /F /IM python.exe >nul 2>&1

echo 🔄 Killed previous processes...
timeout /t 2 /nobreak

REM Start backend in new window
echo 🚀 Starting Backend Server (Port 8002)...
start "Backend Server" cmd /k "cd backend && .\venv\Scripts\python -m uvicorn app.main:app --host 127.0.0.1 --port 8002"

timeout /t 3 /nobreak

REM Start frontend in new window  
echo 🌐 Starting Web Server (Port 3000)...
start "Web Server" cmd /k "cd web && python -m http.server 3000"

timeout /t 2 /nobreak

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║  ✅ Both Servers Are Running!                             ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
echo 📱 Web App:    http://localhost:3000
echo 🔌 API Docs:   http://localhost:8002/docs
echo.
echo 👤 Test Account:
echo    Email:    test@test.com
echo    Password: test123
echo.
echo 📖 To stop: Close both windows or press Ctrl+C in each
echo.

REM Open browser
echo 🌍 Opening browser...
start "" http://localhost:3000

echo.
pause
