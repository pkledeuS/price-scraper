from database.db import SessionLocal
from database.models import Productos

def seed_data():
    db = SessionLocal()
    try:
        nuevo_producto = Productos(
            url="https://www.solotodo.cl/products/364195-sony-playstation-5-slim-825-gb-all-digital-glacier-white-astro-bot-gran-turismo-7",
            store="Solotodo",
            name="PlayStation Astro Bot Gran Turismo 7 Digital PlayStation 5 Slim CFI-2115B01X 825GB PlayStation 5 Digital Blanco",
            target_price=650000
        )
        
        db.add(nuevo_producto)
        db.commit()
        db.refresh(nuevo_producto)
        print(f"Nuevo producto agregado. ID: {nuevo_producto.id}")
    except Exception as e:
        db.rollback()
        print(f"Ocurrió un error al insertar los datos: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()