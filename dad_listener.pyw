import time
import requests
import subprocess
import urllib.parse
import sys
import os
import tempfile
import random
from datetime import datetime

# Import configuration
from config import BOT_TOKEN, ALLOWED_USERS, SENDER_NAMES, GIPHY_API_KEY


# --- CONFIG ---
POLL_INTERVAL = 3  # seconds
OFFSET_FILE = "last_offset.txt"
GIF_CACHE_FILE = "gif_cache.txt"
SHOWN_MESSAGES = set()
# --------------

def load_last_offset():
    """Load the last message offset from file"""
    try:
        if os.path.exists(OFFSET_FILE):
            with open(OFFSET_FILE, 'r') as f:
                return int(f.read().strip())
    except:
        pass
    return None

def save_last_offset(offset):
    """Save the last message offset to file"""
    try:
        with open(OFFSET_FILE, 'w') as f:
            f.write(str(offset))
    except:
        pass

def get_gif_url_for_keyword(keyword):
    """Get a random GIF URL for the given keyword from Giphy"""
    try:
        api_key = "YOUR_GIPHY_API_KEY"  # You can get a free API key from Giphy
        url = f"https://api.giphy.com/v1/gifs/random?api_key={api_key}&tag={keyword}&rating=pg"
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("data"):
                return data["data"].get("images", {}).get("original", {}).get("url")
    except:
        pass
    return None

def create_html_popup(text, gif_url):
    """Create HTML file with message and GIF"""
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>הודעה מאמא ואבא</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }}
        .container {{
            background: white;
            border-radius: 20px;
            padding: 30px;
            max-width: 500px;
            width: 100%;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            text-align: center;
        }}
        .message {{
            font-size: 28px;
            color: #2C3E50;
            margin-bottom: 20px;
            font-weight: bold;
            line-height: 1.4;
        }}
        .gif-container {{
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }}
        .gif-container img {{
            width: 100%;
            height: auto;
            display: block;
        }}
    </style>
    <script>
        // Center window on screen
        function centerWindow() {{
            window.moveTo(
                (screen.width - window.outerWidth) / 2,
                (screen.height - window.outerHeight) / 2
            );
        }}
        
        // Center when page loads and every second for a few seconds
        window.onload = function() {{
            setTimeout(centerWindow, 100);
            setTimeout(centerWindow, 500);
            setTimeout(centerWindow, 1000);
        }};
    </script>
</head>
<body>
    <div class="container">
        <div class="message">{text}</div>
        <div class="gif-container">
            <img src="{gif_url}" alt="GIF">
        </div>
    </div>
</body>
</html>"""
    
    # Save to temp file
    try:
        temp_dir = tempfile.gettempdir()
        html_path = os.path.join(temp_dir, "telegram_popup.html")
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        return html_path
    except:
        return None

def get_random_gif():
    """Get a random GIF from Giphy API"""
    try:
        url = f"https://api.giphy.com/v1/gifs/random?api_key={GIPHY_API_KEY}&tag=&rating=pg-13"
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("data") and data["data"].get("images", {}).get("original", {}).get("url"):
                return data["data"]["images"]["original"]["url"]
    except:
        pass
    
    return None

def show_web_popup(text):
    """Show popup with message and relevant GIF using web browser"""
    try:
        gif_url = get_random_gif()
        
        # Fallback to local list if online fails
        if not gif_url:
            gif_urls = [
                f"https://media.giphy.com/media/l0MYt5jPR6QX5pnqM/giphy.gif",
                f"https://media.giphy.com/media/3o7TKSjRrfIPjeiVyM/giphy.gif",
                f"https://media.giphy.com/media/xT0xeJpnrWC4XWblEk/giphy.gif",
                f"https://media.giphy.com/media/JIX9t2j0ZTN9S/giphy.gif",
                f"https://media.giphy.com/media/umSnf34XDEfpu/giphy.gif",
                f"https://media.giphy.com/media/3oz8xAFtqoOUUrsh7W/giphy.gif",
                f"https://media.giphy.com/media/l3q2K5jinAlChoCLS/giphy.gif",
                f"https://media.giphy.com/media/xT9IgG50Fb7Mi0prBC/giphy.gif",
                f"https://media.giphy.com/media/26u4cqiYI30juCOGY/giphy.gif",
                f"https://media.giphy.com/media/O5NyCibf93upy/giphy.gif",
            ]
            gif_url = random.choice(gif_urls)
        
        # Create HTML popup
        html_path = create_html_popup(text, gif_url)
        
        if html_path:
            print(f"🌐 Opening popup with message and GIF...")
            
            # Calculate window position once
            import ctypes
            user32 = ctypes.windll.user32
            screen_width = user32.GetSystemMetrics(0)
            screen_height = user32.GetSystemMetrics(1)
            window_width = 550
            window_height = 700
            x = (screen_width - window_width) // 2
            y = (screen_height - window_height) // 2
            
            # Try Chrome first
            result = subprocess.call(
                f'start chrome --app="file://{html_path}" --window-size={window_width},{window_height} --window-position={x},{y}',
                shell=True,
                creationflags=subprocess.CREATE_NEW_PROCESS_GROUP
            )
            if result == 0:
                return True
            
            # Try Edge fallback
            result = subprocess.call(
                f'start msedge --app="file://{html_path}" --window-size={window_width},{window_height} --window-position={x},{y}',
                shell=True,
                creationflags=subprocess.CREATE_NEW_PROCESS_GROUP
            )
            if result == 0:
                return True
            
            # Final fallback to default browser
            try:
                import webbrowser
                webbrowser.open(f'file://{html_path}')
                return True
            except Exception as e:
                print(f"❌ Could not open browser: {e}")
                return False
        else:
            print(f"❌ Could not create popup HTML file")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error showing popup: {e}")
        return False

def get_telegram_messages(offset):
    """Get new messages from Telegram Bot API"""
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
        params = {
            "timeout": 10,
            "offset": offset,
            "allowed_updates": ["message"]
        }
        
        response = requests.get(url, params=params, timeout=15)
        if response.status_code == 200:
            data = response.json()
            if data.get("ok"):
                return data.get("result", [])
        return []
    except Exception as e:
        print(f"Error fetching messages: {e}")
        return []

def main():
    print("🤖 Telegram Bot Listener started...")
    print(f"📡 Polling every {POLL_INTERVAL} seconds")
    print(f"👥 Allowed users: {len(ALLOWED_USERS)} whitelisted")
    
    offset = load_last_offset()
    if offset:
        print(f"📋 Resuming from offset {offset}")
    
    message_count = 0
    
    while True:
        try:
            messages = get_telegram_messages(offset)
            
            for item in messages:
                update_id = item.get("update_id")
                
                # Skip if already shown in this session
                if update_id in SHOWN_MESSAGES:
                    continue
                
                SHOWN_MESSAGES.add(update_id)
                
                # Keep set small - only keep recent IDs
                if len(SHOWN_MESSAGES) > 1000:
                    SHOWN_MESSAGES.clear()
                    SHOWN_MESSAGES.add(update_id)
                
                offset = update_id + 1
                save_last_offset(offset)
                
                if "message" in item:
                    message = item["message"]
                    user_id = message.get("from", {}).get("id")
                    
                    # Check if user is whitelisted
                    if user_id in ALLOWED_USERS:
                        message_count += 1
                        timestamp = datetime.now().strftime("%H:%M")
                        
                        # Get sender name
                        sender_name = SENDER_NAMES.get(user_id, "אמא ואבא")
                        
                        # Always show animation for every message
                        if "text" in message:
                            msg_text = message["text"]
                            full_text = f"הודעה מ{sender_name}: {msg_text}"
                            print(f"📨 [{timestamp}] New message from {sender_name}: {msg_text}")
                            show_web_popup(full_text)
                        
                        # Check for animations/GIFs
                        elif "animation" in message:
                            print(f"🎬 [{timestamp}] Received GIF from {sender_name}")
                            show_web_popup(f"מ{sender_name}: 🎬 GIF")
                        
                        # Check for documents that might be GIFs
                        elif "document" in message:
                            doc = message["document"]
                            if doc.get("mime_type") == "image/gif":
                                print(f"🎬 [{timestamp}] Received GIF from {sender_name}")
                                show_web_popup(f"מ{sender_name}: 🎬 GIF")
            
            time.sleep(POLL_INTERVAL)
            
        except KeyboardInterrupt:
            print(f"\n🛑 Stopping listener... Processed {message_count} messages")
            break
        except Exception as e:
            print(f"❌ Error in main loop: {e}")
            time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    print("🌐 Telegram Bot - Opens clean browser popups with GIFs")
    print("💡 Chrome or Edge recommended for best experience")
    print()
    
    # Validate configuration
    if BOT_TOKEN == "YOUR_TELEGRAM_BOT_TOKEN":
        print("❌ ERROR: Please update BOT_TOKEN in config.py")
        sys.exit(1)
    
    main()