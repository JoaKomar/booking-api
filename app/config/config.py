import os
from dotenv import load_dotenv

load_dotenv()

DATBASE_URL = os.getenv("DATABASE_URL")

