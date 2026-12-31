import os
from dotenv import load_dotenv

load_dotenv()

bot_name = os.getenv("BOT_NAME")
bot_version = os.getenv("BOT_VERSION")

print(bot_name)
print(bot_version)