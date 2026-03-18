import os

from dotenv import load_dotenv

# To load the environment variables from the

load_dotenv()

config_variables = {
'DB_HOST' : os.getenv("DB_HOST").strip('"'),
'DB_PORT' : int(os.getenv("DB_PORT")),
'DB_USER' : os.getenv("DB_USER").strip('"'),
'DB_PASSWORD' : os.getenv("DB_PASSWORD").strip('"'),
'DB_NAME' : os.getenv("DB_NAME").strip('"')
}


## This is to check for any missing variables in the .env file
for name,value in config_variables.items():
    
    if value is None or value == "":
        raise ValueError(f"'{name}' cannot be None")
    

