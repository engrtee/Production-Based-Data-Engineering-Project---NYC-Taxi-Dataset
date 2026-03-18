from sqlalchemy import create_engine
from sqlalchemy import URL
from sqlalchemy import text
import os
from config import settings as config




url_object = URL.create(
    drivername="postgresql+psycopg2",
    username= config.config_variables['DB_USER'],
    password=config.config_variables['DB_PASSWORD'],
    host=config.config_variables['DB_HOST'],
    port=config.config_variables['DB_PORT'],
    database=config.config_variables['DB_NAME']
)





engine = create_engine(url_object)

# with engine.connect() as connection:
#     result = connection.execute("SELECT * FROM nyc_yellowtaxi LIMIT 19;")
#     print(result.fetchone())

try:
	with engine.connect() as connection:
		result = connection.execute(text("SELECT 1"))
		print("Connection successful:", result.scalar())
except Exception as e:
	print("Failed")