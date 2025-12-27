from dotenv import load_dotenv
import os

load_dotenv()

REFRESH_TOKEN_SECRET = os.getenv("REFRESH_TOKEN_SECRET")
ACCESS_TOKEN_SECRET = os.getenv("ACCESS_TOKEN_SECRET")
DB_URL = os.getenv("DB_URL")