telegram-session-bot/
├── bot.py
├── config.py
├── requirements.txt
├── utils.py
├── handlers/
│   ├── account.py
│   ├── withdraw.py
│   ├── support.py
│   └── country_list.py
└── sessions/
    └── (saved session files)

# --- bot.py ---
from pyrogram import Client, filters
from pyrogram.types import Message, ReplyKeyboardMarkup
import os
from config import *
from handlers.account import account_handler
from handlers.withdraw import withdraw_handler
from handlers.support import support_handler
from handlers.country_list import cap_handler

bot = Client("bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@bot.on_message(filters.command("start"))
async def start(_, message: Message):
    await message.reply("""
🤖 Welcome to the Telegram Session Generator Bot
Use the menu buttons to navigate.
""", reply_markup=ReplyKeyboardMarkup([
        ["📲 Create New Session"],
        ["💰 Check Balance", "🌐 Country List"],
        ["📤 Withdraw", "🆘 Support"]
    ], resize_keyboard=True))

@bot.on_message(filters.command("account") | filters.regex("Check Balance"))
async def account(_, msg):
    await account_handler(bot, msg)

@bot.on_message(filters.command("withdraw") | filters.regex("Withdraw"))
async def withdraw(_, msg):
    await withdraw_handler(bot, msg)

@bot.on_message(filters.command("support") | filters.regex("Support"))
async def support(_, msg):
    await support_handler(bot, msg)

@bot.on_message(filters.command("cap") | filters.regex("Country List"))
async def cap(_, msg):
    await cap_handler(bot, msg)

bot.run()

# --- config.py ---
API_ID = 24858081
API_HASH = "bc375f9cd0a8611ecda2a2afa122c61c"
BOT_TOKEN = "8031683459:AAHH6xfsGsiKGonEzf0GT62OmbEHe8hWaN8"
CHANNEL_ID = -1002807451631
ADMIN_ID = 6817555133
SESSION_2FA_PASSWORD = "5566"

# --- requirements.txt ---
pyrogram
tgcrypto

# --- utils.py ---
def get_user_info(user):
    return f"""
🎫 Your user account in the robot:

👤ID: {user.id}
🥅  Totally success account : {user.success}
💰 Your balance: {user.balance}$
⏰ This post was taken in {user.timestamp}
"""

# --- handlers/account.py ---
from utils import get_user_info

async def account_handler(bot, msg):
    user = type('User', (), {
        "id": msg.from_user.id,
        "success": 5,
        "balance": 3.50,
        "timestamp": msg.date.strftime("%Y-%m-%d %H:%M:%S")
    })()
    await msg.reply(get_user_info(user))

# --- handlers/withdraw.py ---
from utils import get_user_info
from config import CHANNEL_ID

async def withdraw_handler(bot, msg):
    user = type('User', (), {
        "id": msg.from_user.id,
        "success": 5,
        "balance": 3.50,
        "timestamp": msg.date.strftime("%Y-%m-%d %H:%M:%S")
    })()
    await msg.reply(get_user_info(user) + "\nChoose your withdrawal method:",
        reply_markup=ReplyKeyboardMarkup([
            ["USDT (BEP20)"],
            ["TRX"],
            ["BKASH"]
        ], resize_keyboard=True))

    await bot.send_message(CHANNEL_ID, f"📤 Withdrawal Request\n\n{get_user_info(user)}")

# --- handlers/support.py ---
async def support_handler(bot, msg):
    await msg.reply("Contact Support: @xrd_didox")

# --- handlers/country_list.py ---
async def cap_handler(bot, msg):
    await msg.reply("🌐 Available Countries:\n🇧🇩 BD - $0.30\n🇮🇳 IN - $0.25\n🇵🇰 PK - $0.28\n🇺🇸 US - $0.40")
