import logging
import os
from datetime import datetime

def get_logger(name: str) -> logging.Logger:
    """
    Returns a configured logger that writes to both console and file.
    Log files are stored in reports/logs/ with a timestamp.
    """
    os.makedirs("reports/logs", exist_ok=True)
    log_file = f"reports/logs/test_run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    if not logger.handlers:
        # Console handler
        console = logging.StreamHandler()
        console.setLevel(logging.INFO)
        console.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))

        # File handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        ))

        logger.addHandler(console)
        logger.addHandler(file_handler)

    return logger
