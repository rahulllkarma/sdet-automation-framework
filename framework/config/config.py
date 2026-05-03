import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """
    Centralised environment-aware configuration.
    Supports multiple environments: dev, staging, prod.
    """
    BASE_URL = os.getenv("BASE_URL", "https://jsonplaceholder.typicode.com")
    ENV = os.getenv("ENV", "dev")
    TIMEOUT = int(os.getenv("TIMEOUT", 10))
    RETRY_COUNT = int(os.getenv("RETRY_COUNT", 3))

    HEADERS = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

config = Config()
