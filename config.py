import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
TAG_DELAY = int(os.getenv("TAG_DELAY",3))

MAX_MEMBERS = 100000
BOT_VERSION = "1.0"
BOT_NAME = "DrakeTagBot"