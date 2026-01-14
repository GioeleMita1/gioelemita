
import os

# Configurazione database
DB_HOST: str = os.getenv("DB_HOST", "localhost")
DB_PORT: int = int(os.getenv("DB_PORT", "5434"))
DB_USER: str = os.getenv("DB_USER", "biblioteca_user")
DB_PASSWORD: str = os.getenv("DB_PASSWORD", "biblioteca_password")
DB_NAME: str = os.getenv("DB_NAME", "biblioteca_db")

# URL di connessione 
DATABASE_URL: str = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)
