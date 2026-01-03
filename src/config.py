import os
from dotenv import load_dotenv


load_dotenv()  # take environment variables from .env.


class Config:
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
    DEBUG = os.getenv("DEBUG", "False").lower() in ("true", "1", "t")
    # Add other configuration variables here


# You can access configuration like:
# config = Config()
# print(config.ENVIRONMENT)
