@echo off
echo Installing Telegram Bot to Windows Startup...
echo.

REM Get current directory where this script is located
set SCRIPT_DIR=%~dp0

REM Create the startup batch file
set STARTUP_BAT=%SCRIPT_DIR%start_listener.bat
echo @echo off > "%STARTUP_BAT%"
echo cd /d "%SCRIPT_DIR%" >> "%STARTUP_BAT%"
echo pythonw.exe dad_listener.pyw >> "%STARTUP_BAT%"

REM Copy to Windows Startup folder
set STARTUP_FOLDER=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup
copy "%STARTUP_BAT%" "%STARTUP_FOLDER%\" >nul 2>&1

if %errorlevel% equ 0 (
    echo ✅ Successfully installed to Windows Startup!
    echo 📂 Startup file: %STARTUP_FOLDER%\start_listener.bat
    echo.
    echo 🌐 Browser popups will start automatically on boot.
    echo 💡 Make sure Chrome or Edge is installed for best experience.
    echo.
    echo 🔄 To stop auto-startup, delete start_listener.bat from Startup folder.
) else (
    echo ❌ Failed to install to startup folder.
    echo 📂 Please manually copy start_listener.bat to:
    echo    %STARTUP_FOLDER%
)

echo.
echo 📋 Installation complete!
pause