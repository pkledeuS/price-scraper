import re
import logging
from bs4 import BeautifulSoup 
from .scraper import PriceScraper

logger = logging.getLogger(__name__)

# No funciona
def parse_mercado_libre(html: str):
    soup = BeautifulSoup(html, 'html.parser')
    precio_int = None
    precio_elemento = soup.select_one("span.andes-money-amount__fraction")

    if precio_elemento:
        texto_precio = precio_elemento.text
        texto_limpio = texto_precio.replace('.', '').strip()

        try:
            precio_int = int(texto_limpio)
        except ValueError:
            logger.warning("No se pudo convertir el precio a entero: %s", texto_limpio)
    else:
        logger.warning("No se encontró el elemento del precio para Mercado Libre.")
        
    return {
        "store": "Mercado Libre",
        "title": "Ejemplo Producto ML",
        "price": precio_int
    }
# No funciona
def parse_falabella(html: str):
    soup = BeautifulSoup(html, 'html.parser')
    precio_int = None
    precio_elemento = soup.select_one("span.copy12.primary.bold")

    if precio_elemento:
        texto_precio = precio_elemento.text
        texto_limpio = texto_precio.replace('$', '').replace('.', '').strip()

        try:
            precio_int = int(texto_limpio)
        except ValueError:
            logger.warning("No se pudo convertir el precio a entero: %s", texto_limpio)
    else:
        logger.warning("No se encontró el elemento del precio para Falabella.")

    return {
        "store": "Falabella",
        "title": "Aun por extraer",
        "price": precio_int
    }

def parse_solotodo(html: str):
    soup = BeautifulSoup(html, 'html.parser')
    precio_int = None
    precio_elemento = soup.find("h2", string=re.compile(r"\$"))

    if precio_elemento:
        texto_precio = precio_elemento.text
        texto_limpio = texto_precio.replace('$', '').replace('.', '').strip()

        try:
            precio_int = int(texto_limpio)
        except ValueError:
            logger.warning("No se pudo convertir el precio a entero: %s", texto_limpio)
    else:
        logger.warning("No se encontró el elemento del precio para Solotodo.")

    return {
        "store": "Solotodo",
        "title": "Aun por extraer",
        "price": precio_int
    }

def get_product_data(url: str):
    scraper = PriceScraper()
    html = scraper.get_html(url)

    if not html:
        return None
    
    if "mercadolibre" in url:
        return parse_mercado_libre(html)
    elif "falabella" in url:
        return parse_falabella(html)
    elif "solotodo" in url:
        return parse_solotodo(html)
    else:
        logger.warning("URL no reconocida: %s", url)
        return None