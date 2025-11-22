from fastapi import FastAPI # Importa FastAPI
from fastapi.middleware.cors import CORSMiddleware # Importa el middleware CORS
import models # Importa los modelos para crear las tablas
from database import create_db_and_tables # Importa la funcion para crear la base de datos y las tablas
from contextlib import asynccontextmanager # Importa el manejador de contexto asincronico
from autos import router as autos_router # Router para autos
from ventas import router as ventas_router # Router para ventas

@asynccontextmanager # Manejador de contexto para el ciclo de vida de la aplicacion
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan) # Crea la aplicacion FastAPI

app.include_router(autos_router) 
app.include_router(ventas_router)

app.add_middleware(  # Configura el middleware CORS
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/") 
def home():
    return {"message": "API de gestion de autos y ventas. TP1 programacion consulta /docs para ver mas info."}