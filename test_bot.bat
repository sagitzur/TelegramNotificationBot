@echo off
echo 🧪 Testing Telegram Bot
echo =======================
echo.

REM Check if config exists
if not exist "config.py" (
    echo ❌ ERROR: config.py not found!
    echo 💡 Please run setup.bat first
    pause
    exit /b 1
)

REM Test configuration
echo 🔧 Checking configuration...
python -c "import sys; sys.path.insert(0, '.'); from config import BOT_TOKEN, ALLOWED_USERS; print(f'Bot Token: {BOT_TOKEN[:10]}...{BOT_TOKEN[-4:] if len(BOT_TOKEN) > 14 else \"\"}'); print(f'Allowed Users: {len(ALLOWED_USERS)} users'); print('✅ Configuration looks good!' if BOT_TOKEN != 'YOUR_TELEGRAM_BOT_TOKEN' and len(ALLOWED_USERS) == 2 else '❌ Please update config.py')"

if %errorlevel% neq 0 (
    echo.
    echo ❌ Configuration test failed!
    echo 💡 Please edit config.py with your bot token and user IDs
    pause
    exit /b 1
)

REM Test network connection
echo.
echo 🌐 Testing network connectivity...
python -c "import requests; resp = requests.get('https://api.telegram.org', timeout=5); print('✅ Telegram API reachable' if resp.status_code == 200 else '❌ Cannot reach Telegram API')"

if %errorlevel% neq 0 (
    echo.
    echo ❌ Network test failed!
    echo 💡 Please check your internet connection
    pause
    exit /b 1
)

REM Run the bot
echo.
echo 🚀 Starting bot listener...
echo 📝 Bot will run in background.
echo 💡 Send a message to your bot to test popups
echo 🛑 Press Ctrl+C in this window to stop the bot
echo.
pythonw dad_listener.pyw

echo.
echo Bot stopped.
pause