from dotenv import load_dotenv
import os
from pydantic import BaseModel

load_dotenv()

class Settings(BaseModel):
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    database_url: str = os.getenv("DATABASE_URL")

settings = Settings()