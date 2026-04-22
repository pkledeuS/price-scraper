# Price Scraper

Un bot automatizado construido en Python que monitorea los precios de productos en diversas tiendas web (Mercado Libre, Falabella y SoloTodo). Si el precio de un producto baja y alcanza tu "precio objetivo", el bot te enviará inmediatamente una alerta por correo electrónico.

## Características

- **Web Scraping:** Extracción automática de precios utilizando `BeautifulSoup4`.
- **Soporte Multi-Tienda:** Reglas de extracción independientes para Mercado Libre, Falabella y SoloTodo.
- **Base de Datos Local:** Historial de precios y productos almacenados en SQLite utilizando `SQLAlchemy 2.0`.
- **Alertas Automatizadas:** Integración nativa con SMTP de Gmail (STARTTLS) para envío de notificaciones.
- **Precios Objetivos:** Cada producto tiene su propio `target_price` personalizado.

## Tecnologías

- [Python 3.x](https://www.python.org/)
- [SQLAlchemy 2.0](https://www.sqlalchemy.org/) (ORM)
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) (Scraping)
- [python-dotenv](https://pypi.org/project/python-dotenv/) (Variables de entorno)
- SQLite (Base de datos nativa)

## Instalación

1. Clona este repositorio o descarga los archivos.
2. Abre tu terminal en la carpeta del proyecto y crea un entorno virtual:
   ```bash
   python -m venv venv
   ```
3. Activa el entorno virtual:
   - **Windows:** `venv\Scripts\activate`
   - **Mac/Linux:** `source venv/bin/activate`
4. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Configuración del Entorno (.env)

Crea un archivo llamado `.env` en la raíz del proyecto. Deberás rellenarlo con tus propios datos, en particular la **Contraseña de Aplicación** de Gmail (no uses tu contraseña habitual).

```env
DATABASE_URL=sqlite:///./scraper.db
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=tu_correo@gmail.com
SMTP_PASSWORD=tu_app_password_de_google_de_16_letras
RECEIVER_EMAIL=correo_destino@email.com
```
*Nota: Para generar el `SMTP_PASSWORD`, ve a tu cuenta de Google -> Seguridad -> Verificación en 2 pasos -> Contraseñas de Aplicaciones.*

## Cómo usarlo

1. **Inicializar la Base de Datos:**
   Ejecuta el archivo principal por primera vez. Esto creará automáticamente el archivo `scraper.db` y las tablas necesarias.
   ```bash
   python main.py
   ```

2. **Cargar Datos de Prueba (Seed):**
   Puedes insertar productos manualmente a la base de datos editando el archivo `seed.py` o simplemente ejecutándolo para cargar el producto de prueba inicial:
   ```bash
   python seed.py
   ```

3. **Ejecutar el Scraper:**
   Corre el archivo principal. El bot consultará tu base de datos, irá a las URL, revisará los precios e ingresará el historial. Si encuentra una ganga, ¡te llegará un correo!
   ```bash
   python main.py
   ```