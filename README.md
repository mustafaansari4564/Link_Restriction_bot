# 🔒 Discord Link Restriction Bot

A lightweight and configurable Discord moderation bot built with **discord.py** that automatically deletes messages containing links from unauthorized users.

Perfect for keeping your server free from spam, self-promotion, and unwanted advertisements.

---

## ✨ Features

- 🚫 Automatically detects and removes links.
- 🎭 Allow specific roles to post links.
- ⚠️ Sends a temporary warning message to users.
- 📝 Optional moderation logging to a dedicated channel.
- 🔧 Easy configuration using a `.env` file.
- ⚡ Lightweight and easy to deploy.

---

## How It Works

When a user sends a message:

1. The bot checks if the message contains a URL.
2. If the user has an allowed role, nothing happens.
3. Otherwise:
   - The message is deleted.
   - A warning message is shown for 5 seconds.
   - (Optional) The action is logged in a moderation channel.


---

## Requirements

- Python 3.10+
- Discord Bot Token
- Discord.py 2.3+

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project directory.

```env
BOT_TOKEN=YOUR_DISCORD_BOT_TOKEN

# Message shown when a link is removed
WARN_MESSAGE=🚫 {user}, you do not have permission to post links!

# Enable moderation logs
ENABLE_LOG=true

# Channel ID where logs will be sent
LOG_CHANNEL_ID=123456789012345678

# Comma-separated role IDs that may post links
ALLOWED_ROLE_IDS=111111111111111111,222222222222222222
```

---

## Running the Bot

```bash
python bot.py
```

If everything is configured correctly, you'll see something similar to:

```
✅ Logged in as YourBot
🔒 Link filter active
🎭 Allowed role IDs: [...]
📋 Logging enabled: True
```

---

## Required Discord Permissions

The bot should have:

- Read Messages
- Send Messages
- Manage Messages
- Embed Links
- Read Message History
- View Channels

Also make sure **Message Content Intent** is enabled in the Discord Developer Portal.


---

## Logging

When logging is enabled, the bot sends an embed containing:

- User
- Channel
- Message content

This helps moderators review blocked messages.

---

## Project Structure

```
.
├── bot.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

## Dependencies

- discord.py
- python-dotenv

Install with:

```bash
pip install -r requirements.txt
```

---

## Future Ideas

- Whitelist specific channels
- Blacklist specific domains
- Slash commands
- Database support
- Auto timeout after repeated violations
- Web dashboard
- Multi-language support

---

## Contributing

Contributions, feature requests, and bug reports are welcome.

Feel free to fork the repository and submit a pull request.

---

⭐ If this project helped you, consider giving it a star on GitHub!
