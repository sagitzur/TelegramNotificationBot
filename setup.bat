@echo off
setlocal enabledelayedexpansion

echo 🚀 Telegram Bot - One-Click Setup
echo ==================================
echo.

REM Check if config.py exists
if not exist "config.py" (
    echo 📝 Creating config.py from template...
    if exist "config_example.py" (
        copy "config_example.py" "config.py" >nul
        echo ✅ config.py created successfully!
        echo.
        echo ⚠️  IMPORTANT: Edit config.py with your:
        echo    - Telegram Bot Token (from @BotFather)
        echo    - User IDs (from @userinfobot)
        echo.
        echo 📝 Opening config.py for editing...
        notepad config.py
        pause
    ) else (
        echo ❌ ERROR: config_example.py not found!
        pause
        exit /b 1
    )
) else (
    echo ✅ config.py already exists
)

REM Install dependencies
echo.
echo 📦 Installing Python dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo ✅ Dependencies installed successfully!

REM Test configuration
echo.
echo 🧪 Testing configuration...
python -c "import sys; sys.path.insert(0, '.'); from config import BOT_TOKEN, ALLOWED_USERS; print('✅ Configuration valid!' if BOT_TOKEN != 'YOUR_TELEGRAM_BOT_TOKEN' and len(ALLOWED_USERS) == 2 else '❌ Please update config.py')"
if %errorlevel% neq 0 (
    echo ❌ Configuration test failed. Please check config.py
    pause
    exit /b 1
)

REM Install to startup
echo.
echo 🔄 Installing to Windows Startup...
call install_startup.bat

echo.
echo 🎉 Setup Complete!
echo ================
echo.
echo 📋 What's next:
echo 1. Edit config.py with your bot token and user IDs
echo 2. Run test: pythonw dad_listener.pyw
echo 3. Send a message to your bot to test
echo 4. The bot will auto-start on Windows boot
echo.
echo 🌐 Popups will open in Chrome/Edge app mode
echo 💡 To uninstall: run uninstall_startup.bat
echo.
pause