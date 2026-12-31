
import os
from typing import Final
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Carga de variables de entorno (.env)
load_dotenv()

# DB Constantes
DB_HOST: Final[str] = os.getenv("DB_HOST", "localhost")
DB_PORT: Final[int] = int( os.getenv("DB_PORT", "3306") ) 
DB_USER: Final[str]  = os.getenv("DB_USER", "")
DB_PASSWORD: Final[str]  = os.getenv("DB_PASSWORD", "")
DB_NAME: Final[str]  = os.getenv("DB_NAME", "movix_db")

# Cadena de conexion a base de datos MySQL
DATABASE_URL: Final[URL] = URL.create(
    drivername= "mysql+pymysql",
    username= DB_USER,
    password= DB_PASSWORD,
    host= DB_HOST,
    port= DB_PORT,
    database= DB_NAME
)

# Conexion a MySQL
engine = create_engine(
    url= DATABASE_URL,
    echo= True,  # Permite habilitar la visualizacion de las consultas SQL en la Terminal
    pool_pre_ping = True,  # Verifica que la conexión siga viva antes de usarla
)

# Fábrica de sesiones (cada consulta o transacción usa una sesión)
SessionLocal = sessionmaker( bind=engine, autoflush=False, autocommit=False )


# Clase base de la que heredarán tus modelos (tablas)
class Base(DeclarativeBase):
    """Clase base de la que heredarán tus modelos (tablas)"""
    pass


def test_connection() -> None:
    """Prueba rápida para confirmar que MySQL responde."""
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("Conexión exitosa a MySQL:", result.scalar()) # print: 1


if __name__ == "__main__":
    test_connection()