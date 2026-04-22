import smtplib
import ssl
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import SMTP_SERVER, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, RECEIVER_EMAIL

logger = logging.getLogger(__name__)

def send_alert(product_name: str, url: str, price: int, target_price: int):
    if not all([SMTP_SERVER, SMTP_USER, SMTP_PASSWORD, RECEIVER_EMAIL]):
        logger.error("Error: Faltan variables SMTP en el archivo .env.")
        return

    msg = MIMEMultipart()
    msg['From'] = SMTP_USER
    msg['To'] = RECEIVER_EMAIL
    msg['Subject'] = f"ALERTA: {product_name} alcanzo tu precio objetivo"

    body = f"""Hola,

El siguiente producto ha bajado de tu meta de precio:

Producto: {product_name}
Precio Actual: ${price:,} 
Tu Meta: ${target_price:,}

Enlace: {url}

Saludos,
Price Scraper Bot
"""
    msg.attach(MIMEText(body, 'plain', 'utf-8'))

    context = ssl.create_default_context()
    server = None

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.ehlo()
        server.starttls(context=context)
        server.ehlo()
        
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(msg)
        
        logger.info(f"Correo de alerta para '{product_name}' enviado correctamente a {RECEIVER_EMAIL}.")

    except smtplib.SMTPAuthenticationError:
        logger.error("Error SMTPAuth: Revisa tu contrasena de aplicacion.")
    except Exception as e:
        logger.error(f"Fallo al enviar la alerta de correo: {e}")
    finally:
        if server:
            try:
                server.quit()
            except Exception:
                pass
