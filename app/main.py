from fastapi import FastAPI
from app.database.conexion import Base, engine
from app.models import usuario, reunion
from app.routes import usuarios, reuniones

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Gestión de Reuniones",
    description="API REST con FastAPI, PostgreSQL y arquitectura por capas. Incluye CRUD independiente de usuarios.",
    version="1.0.0"
)

app.include_router(usuarios.router)
app.include_router(reuniones.router)

@app.get("/", tags=["Inicio"])
def inicio():
    return {
        "mensaje": "API de reuniones funcionando",
        "documentacion": "/docs"
    }

@app.get("/salud", tags=["Inicio"])
def salud():
    return {"estado": "correcto"}