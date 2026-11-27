from datetime import date
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database.conexion import get_db
from app.schemas.reunion_schema import ReunionCrear, ReunionActualizar, ReunionRespuesta
from app.services import reunion_service as service

router = APIRouter(prefix="/reuniones", tags=["Reuniones"])

@router.post("/", response_model=ReunionRespuesta, status_code=201)
def crear_reunion(datos: ReunionCrear, db: Session = Depends(get_db)):
    return service.crear(db, datos)

@router.get("/", response_model=list[ReunionRespuesta])
def listar_reuniones(fecha: date | None = Query(default=None), db: Session = Depends(get_db)):
    if fecha:
        return service.filtrar_fecha(db, fecha)
    return service.listar(db)

@router.get("/{reunion_id}", response_model=ReunionRespuesta)
def obtener_reunion(reunion_id: int, db: Session = Depends(get_db)):
    return service.buscar(db, reunion_id)

@router.put("/{reunion_id}", response_model=ReunionRespuesta)
def actualizar_reunion(reunion_id: int, datos: ReunionActualizar, db: Session = Depends(get_db)):
    return service.actualizar(db, reunion_id, datos)

@router.delete("/{reunion_id}")
def eliminar_reunion(reunion_id: int, db: Session = Depends(get_db)):
    return service.eliminar(db, reunion_id)
