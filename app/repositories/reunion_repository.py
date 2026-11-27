from sqlalchemy.orm import Session
from app.models.reunion import Reunion

def obtener_todos(db: Session):
    return db.query(Reunion).order_by(Reunion.fecha, Reunion.hora).all()

def obtener_por_id(db: Session, reunion_id: int):
    return db.query(Reunion).filter(Reunion.id == reunion_id).first()

def obtener_por_fecha(db: Session, fecha):
    return db.query(Reunion).filter(Reunion.fecha == fecha).order_by(Reunion.hora).all()

def crear(db: Session, datos: dict):
    reunion = Reunion(**datos)
    db.add(reunion)
    db.commit()
    db.refresh(reunion)
    return reunion

def actualizar(db: Session, reunion: Reunion, datos: dict):
    for campo, valor in datos.items():
        setattr(reunion, campo, valor)
    db.commit()
    db.refresh(reunion)
    return reunion

def eliminar(db: Session, reunion: Reunion):
    db.delete(reunion)
    db.commit()
