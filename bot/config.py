import os
from dotenv import load_dotenv

load_dotenv()

<<<<<<< HEAD
BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
DB_PATH = "news_hive.sqlite3"
=======
class Config:
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    OPENROUTER_MODEL = "tngtech/deepseek-r1t-chimera:free"
    OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
>>>>>>> 88e30a5 (Теги не работют!!!)
