from functools import lru_cache # Caché de funciones
from typing import Generator # Generadores de tipos
from urllib.parse import quote_plus # Codificación de URL 
from sqlmodel import SQLModel, Session, create_engine # SQLModel, Sesion y motor de la base de datos
import os
from dotenv import load_dotenv # Cargar variables de entorno

DATABASE_URL = f"postgresql+psycopg://postgres:{quote_plus('postgre54321')}@localhost:5432/autos"
#load_dotenv()  # Carga las variables del archivo .env

#DATABASE_URL = os.getenv("DATABASE_URL")  # Obtiene la URL de la base de datos


engine = create_engine(DATABASE_URL, echo=True) # Crea el motor de la base de datos con echo 

def create_db_and_tables(): # Crea la base de datos y sus tablas
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]: 
    """Get database session"""
    with Session(engine) as session:
        yield session

@lru_cache()
def get_settings():
    """Get database settings"""
    return {
        "database_url": DATABASE_URL
    }