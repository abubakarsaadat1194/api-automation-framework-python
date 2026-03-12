import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://dummyjson.com")
API_KEY = os.getenv("API_KEY", "")