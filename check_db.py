import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load database configuration
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing from .env")

#Create database engine
engine = create_engine(DATABASE_URL)

# Test connection

try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_database();")
        )

        database_name = result.scalar()

        print("Successfully connected to postgreSQL!")
        print(f"Database:{database_name}")

except Exception as error:
    print("Database connection failed.")
    print("Error type:", type(error).__name__)