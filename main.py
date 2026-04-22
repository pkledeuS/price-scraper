import logging
from database.db import engine, Base, SessionLocal
from database import models
from scraper.parser import get_product_data
from alerts.email_alert import send_alert

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        productos_activos = db.query(models.Productos).filter(models.Productos.is_active == True).all()

        if not productos_activos:
            logger.info("No hay productos activos en la base de datos.")
            return
        
        logger.info(f"Se encontraron {len(productos_activos)} productos activos en la base de datos.")

        for producto in productos_activos:
            logger.info(f"Procesando ID: {producto.id}, Nombre: {producto.name}")

            product_data = get_product_data(producto.url)

            precio_actual = product_data.get('price') if product_data else None
            
            if precio_actual is not None:
                nuevo_historial = models.HistorialPrecios(
                    product_id=producto.id,
                    price=precio_actual
                )
                db.add(nuevo_historial)
                logger.info(f"Precio actualizado para {producto.name}: {precio_actual}")

                if producto.target_price and precio_actual <= producto.target_price:
                    logger.info(f"¡ALERTA!: {producto.name} ({precio_actual}) bajó de tu meta de {producto.target_price}! Enviando correo...")
                    
                    try:
                        send_alert(
                            product_name=producto.name,
                            url=producto.url,
                            price=precio_actual,
                            target_price=producto.target_price
                        )
                        logger.info("Correo de alerta enviado exitosamente.")
                    except Exception as email_err:
                        logger.error(f"Fallo al enviar correo de alerta: {email_err}")
            else:
                logger.warning(f"No se pudo extraer el precio para {producto.name} desde {producto.url}")

        db.commit()
    except Exception as e:
        db.rollback()
        logger.error(f"Ocurrió un error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    main()