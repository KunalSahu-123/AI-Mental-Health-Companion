@echo off
REM Start Web Server on Port 3000

echo ========================================
echo Starting Web Interface Server
echo ========================================
echo.

cd web
python -m http.server 3000

pause
