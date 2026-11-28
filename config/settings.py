import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL: str = os.getenv("DATABASE_URL", "").strip()
FERNET_KEY: str = os.getenv("FERNET_KEY", "").strip()
APP_PORT: int = int(os.getenv("APP_PORT", "8080"))

if not DATABASE_URL:
    raise ValueError("Falta configurar DATABASE_URL en el entorno (.env).")
if not FERNET_KEY:
    raise ValueError("Falta configurar FERNET_KEY en el entorno (.env).")
