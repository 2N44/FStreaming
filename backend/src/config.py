from dotenv import load_dotenv
import os
from pydantic import BaseModel

load_dotenv()

class Settings(BaseModel):
    debug: bool=os.getenv("DEBUG", "False").lower() == "true"
    database_url: str=os.getenv("DATABASE_URL")
    acces_token_expire: int=os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
    encryption_key: str=os.getenv("ENCRYPTION_KEY")
    algorithm: str=os.getenv("ALGORITHM")

settings = Settings()