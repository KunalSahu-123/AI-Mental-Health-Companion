#!/usr/bin/env python
"""
All-in-One Setup & Run Script for AI Mental Health Companion
This script sets up and runs both frontend and backend servers
"""

import subprocess
import sys
import os
import time
import threading
import webbrowser
from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).parent.absolute()
BACKEND_DIR = PROJECT_ROOT / "backend"
WEB_DIR = PROJECT_ROOT / "web"

print("╔" + "═" * 58 + "╗")
print("║" + " " * 58 + "║")
print("║  AI Mental Health Companion - Setup & Run Script  " + " " * 3 + "║")
print("║" + " " * 58 + "║")
print("╚" + "═" * 58 + "╝")
print()

def run_backend():
    """Run the backend server"""
    print("🚀 Starting Backend Server (Port 8002)...")
    os.chdir(BACKEND_DIR)
    
    cmd = [
        sys.executable, "-m", "uvicorn",
        "app.main:app",
        "--host", "127.0.0.1",
        "--port", "8002"
    ]
    
    subprocess.run(cmd)

def run_frontend():
    """Run the frontend web server"""
    print("🌐 Starting Web Server (Port 3000)...")
    os.chdir(WEB_DIR)
    
    cmd = [sys.executable, "-m", "http.server", "3000"]
    subprocess.run(cmd)

def main():
    print("Starting both servers...")
    print()
    print("Backend:  http://localhost:8002")
    print("Frontend: http://localhost:3000")
    print("Swagger:  http://localhost:8002/docs")
    print()
    print("Press Ctrl+C to stop all servers")
    print("=" * 60)
    print()
    
    # Start both servers in threads
    backend_thread = threading.Thread(target=run_backend, daemon=True)
    frontend_thread = threading.Thread(target=run_frontend, daemon=True)
    
    backend_thread.start()
    time.sleep(2)  # Wait for backend to start
    frontend_thread.start()
    time.sleep(2)  # Wait for frontend to start
    
    # Open browser
    try:
        print("🌍 Opening browser...")
        webbrowser.open("http://localhost:3000")
    except:
        print("⚠️  Could not open browser automatically")
        print("👉 Open http://localhost:3000 in your browser")
    
    try:
        # Keep main thread alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n✋ Shutting down...")
        sys.exit(0)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
