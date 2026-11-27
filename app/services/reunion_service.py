from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.repositories import reunion_repository as repo

def listar(db: Session):
    return repo.obtener_todos(db)

def buscar(db: Session, reunion_id: int):
    reunion = repo.obtener_por_id(db, reunion_id)
    if not reunion:
        raise HTTPException(status_code=404, detail="Reunión no encontrada")
    return reunion

def filtrar_fecha(db: Session, fecha):
    return repo.obtener_por_fecha(db, fecha)

def crear(db: Session, datos):
    return repo.crear(db, datos.model_dump())

def actualizar(db: Session, reunion_id: int, datos):
    reunion = buscar(db, reunion_id)
    return repo.actualizar(db, reunion, datos.model_dump())

def eliminar(db: Session, reunion_id: int):
    reunion = buscar(db, reunion_id)
    repo.eliminar(db, reunion)
    return {"mensaje": "Reunión eliminada correctamente"}
