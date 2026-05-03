from dotenv import load_dotenv
import os

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
DEADLOCK_API_URL = "https://api.deadlock-api.com/"