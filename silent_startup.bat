@echo off
REM Enhanced Silent Startup Script - Runs completely hidden
REM ========================================================================

set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

REM Run Python without any console window (pythonw already does this)
REM Using start to further detach from parent process
start "" /B pythonw.exe dad_listener.pyw >nul 2>&1

REM Exit immediately - bot runs in background
exit /b 0
