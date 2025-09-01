@echo off
echo 🦅 Starting HaWk - AI-Powered Bomb Threat Detection System
echo ==========================================================

REM Check if MongoDB is running
echo 📊 Checking MongoDB connection...
tasklist /FI "IMAGENAME eq mongod.exe" 2>NUL | find /I /N "mongod.exe">NUL
if "%ERRORLEVEL%"=="0" (
    echo ✅ MongoDB is running
) else (
    echo ❌ MongoDB is not running. Please start MongoDB first.
    echo    You can start it from Services or run: net start MongoDB
    pause
    exit /b 1
)

REM Check if Python is available
echo 🐍 Checking Python installation...
py --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed or not in PATH. Please install Python 3.8+
    pause
    exit /b 1
)
echo ✅ Python is available

REM Check if Node.js is available
echo 📦 Checking Node.js installation...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js is not installed or not in PATH. Please install Node.js 16+
    pause
    exit /b 1
)
echo ✅ Node.js is available

REM Start Backend
echo 🚀 Starting Backend Server...
cd backend

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    py -m venv venv
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing Python dependencies...
pip install -r requirements.txt

REM Start backend in background
echo 🌐 Starting Flask server on http://localhost:5000
start "HaWk Backend" cmd /k "py app.py"

REM Wait a moment for backend to start
timeout /t 3 /nobreak >nul

REM Start Frontend
echo 🎨 Starting Frontend Server...
cd ..\frontend

REM Install dependencies if needed
if not exist "node_modules" (
    echo 📥 Installing Node.js dependencies...
    npm install
)

REM Start frontend
echo 🌐 Starting React server on http://localhost:3000
start "HaWk Frontend" cmd /k "npm start"

echo.
echo 🎉 HaWk is now running!
echo ==========================================================
echo 📱 Frontend: http://localhost:3000
echo 🔧 Backend API: http://localhost:5000
echo 📊 MongoDB: mongodb://localhost:27017/bomb_threat_db
echo.
echo 🛑 To stop the servers, close the command windows
echo.

pause
