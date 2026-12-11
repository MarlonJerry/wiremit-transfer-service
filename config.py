import os
from dotenv import load_dotenv

# Load environment variables from .env 
load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "development-key")

    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URI")

    SQLALCHEMY_TRACK_MODIFICATIONS = False