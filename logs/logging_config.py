import logging
import logging.handlers
import os

LOG_DIR = os.path.join(os.path.dirname(__file__), '..', 'logs')
LOG_FILE = os.path.join(LOG_DIR, 'workflow.log')

def setup_logging():
    """
    Setup logging configuration for the workflow scripts.
    Logs to file with rotation and also outputs to console.
    """
    os.makedirs(LOG_DIR, exist_ok=True)

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    # Remove all handlers if any exist (to avoid duplicate logs in Jupyter or repeated runs)
    if logger.hasHandlers():
        logger.handlers.clear()

    # File handler with rotation (5 MB max, keep 3 backups)
    file_handler = logging.handlers.RotatingFileHandler(
        LOG_FILE, maxBytes=5 * 1024 * 1024, backupCount=3, encoding='utf-8'
    )
    file_formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(name)s - %(message)s'
    )
    file_handler.setFormatter(file_formatter)
    file_handler.setLevel(logging.DEBUG)

    # Console handler (INFO level)
    console_handler = logging.StreamHandler()
    console_formatter = logging.Formatter('%(levelname)s - %(message)s')
    console_handler.setFormatter(console_formatter)
    console_handler.setLevel(logging.INFO)

    # Add handlers to root logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
