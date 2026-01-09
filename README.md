# Telegram Bot

A Python script that listens for Telegram messages and displays them as clean web browser popups with GIFs.

## Quick Start (Windows)

### 🚀 One-Click Setup
```cmd
setup.bat
```

This will:
- Create `config.py` from template
- Install dependencies
- Install to Windows startup
- Test configuration

### 🧪 Test the Bot
```cmd
test_bot.bat
```

### ⚙️ Manual Setup

#### 1. Get Your Telegram Bot Token
- Open Telegram and search for @BotFather
- Send `/newbot` and follow the instructions
- Copy the bot token

#### 2. Get Your User IDs
- Open Telegram and search for @userinfobot
- Send any message to this bot
- Get your User ID (e.g., `Id: 123456789`)
- Do this for both you and your wife

#### 3. Configure
- Copy `config_example.py` to `config.py`
- Edit `config.py` with your bot token and user IDs

#### 4. Install Dependencies
```cmd
pip install -r requirements.txt
```

#### 5. Install to Startup
```cmd
install_startup.bat
```

## Files

### Main Files
- `dad_listener.py` - Main bot listener with popups
- `config_example.py` - Configuration template
- `requirements.txt` - Python dependencies

### Scripts
- `setup.bat` - One-click setup (recommended)
- `test_bot.bat` - Test bot functionality
- `start_listener.bat` - Run bot manually
- `install_startup.bat` - Install to startup
- `uninstall_startup.bat` - Remove from startup

## How It Works

- Polls Telegram Bot API every 3 seconds
- Opens clean browser windows in "app mode" (no tabs/toolbars)
- Shows relevant GIFs based on message content
- Supports both text messages and animated GIFs
- Only responds to whitelisted users
- Runs silently in background using pythonw.exe

## Features

- ✅ **Whitelist protection** - Only you and your wife
- ✅ **Clean web popups** - No browser chrome
- ✅ **GIF support** - For animations and fun
- ✅ **Hebrew-friendly** - RTL text support
- ✅ **Auto-start** - Windows boot integration
- ✅ **Persistent offset** - No duplicate messages
- ✅ **Error handling** - Robust connection management

## Security

- Your bot token and user IDs are in `config.py`
- `.gitignore` excludes `config.py` from version control
- Only whitelisted users can trigger popups
- No sensitive data logged

## Troubleshooting

### Bot not working?
1. Check `config.py` has correct token and user IDs
2. Run `test_bot.bat` for diagnostics
3. Ensure Chrome or Edge is installed
4. Check internet connection

### No popups appearing?
1. Verify browser is not blocking popups
2. Check if Chrome/Edge is running in app mode
3. Test with `test_bot.bat`

### Want to stop auto-start?
```cmd
uninstall_startup.bat
```

## Requirements

- Windows 10/11
- Python 3.6+
- Chrome or Edge browser
- Internet connection
- Telegram account

## Get Help

1. Get bot token: @BotFather on Telegram
2. Get user IDs: @userinfobot on Telegram
3. Test with: `test_bot.bat`
4. Issues with setup: Run `setup.bat` again