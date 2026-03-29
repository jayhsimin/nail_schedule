import os
from dotenv import load_dotenv

load_dotenv()

# LINE Bot settings
LINE_CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET")
LINE_CHANNEL_ACCESS_TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN")

# Database
DATABASE_URL = "booking.db"