# Telegram Bot Configuration
BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"

# User ID to Name mapping
# Format: user_id: "Name to display"
SENDER_NAMES = {
    123456789: "אמא",      # Replace with Mom's User ID
    987654321: "אבא",      # Replace with Dad's User ID
}

# List of allowed user IDs (for validation)
ALLOWED_USERS = list(SENDER_NAMES.keys())