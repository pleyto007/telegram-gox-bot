import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')
ADMIN_IDS = [int(i) for i in os.getenv('ADMINS', '').split(',') if i]
DB_URL = os.getenv('DB_URL', 'sqlite:///dodox.sqlite3')
