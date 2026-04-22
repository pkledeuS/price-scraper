import os
import logging
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

DATABASE_URL = os.getenv("DATABASE_URL")

SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")

RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")
SCRAPE_INTERVAL_MINUTES = int(os.getenv("SCRAPE_INTERVAL_MINUTES", 60))

if not all([SMTP_SERVER, SMTP_USER, SMTP_PASSWORD, RECEIVER_EMAIL]):
    logger.warning("Faltan variables SMTP en el archivo .env. Las alertas por correo no funcionarán.")