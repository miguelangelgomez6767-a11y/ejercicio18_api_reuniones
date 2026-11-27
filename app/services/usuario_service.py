from sqlalchemy.orm import Session
from pwdlib import PasswordHash
from fastapi import HTTPException
from app.repositories import usuario_repository as repo

password_hash = PasswordHash.recommended()

def listar(db: Session):
    return repo.obtener_todos(db)

def buscar(db: Session, usuario_id: int):
    usuario = repo.obtener_por_id(db, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

def crear(db: Session, datos):
    if repo.obtener_por_correo(db, datos.correo):
        raise HTTPException(status_code=409, detail="El correo ya está registrado")
    return repo.crear(db, {
        "nombre": datos.nombre,
        "correo": datos.correo,
        "password_hash": password_hash.hash(datos.password)
    })

def actualizar(db: Session, usuario_id: int, datos):
    usuario = buscar(db, usuario_id)
    otro = repo.obtener_por_correo(db, datos.correo)
    if otro and otro.id != usuario_id:
        raise HTTPException(status_code=409, detail="El correo ya está registrado")
    return repo.actualizar(db, usuario, {
        "nombre": datos.nombre,
        "correo": datos.correo,
        "password_hash": password_hash.hash(datos.password)
    })

def eliminar(db: Session, usuario_id: int):
    usuario = buscar(db, usuario_id)
    repo.eliminar(db, usuario)
    return {"mensaje": "Usuario eliminado correctamente"}
