@echo off
echo Uninstalling Telegram Bot from Windows Startup...
echo.

set STARTUP_FOLDER=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup
set STARTUP_FILE=%STARTUP_FOLDER%\start_listener.bat

if exist "%STARTUP_FILE%" (
    del "%STARTUP_FILE%"
    echo ✅ Successfully removed from Windows Startup!
    echo 🗑️ Deleted: %STARTUP_FILE%
) else (
    echo ℹ️  No startup file found to remove.
    echo 📂 Checked: %STARTUP_FILE%
)

echo.
echo 📋 Uninstall complete!
pause