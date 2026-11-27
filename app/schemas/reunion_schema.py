from datetime import date, time
from pydantic import BaseModel, ConfigDict, Field

class ReunionBase(BaseModel):
    nombre: str = Field(min_length=2, max_length=150)
    descripcion: str
    lugar: str = Field(min_length=2, max_length=150)
    fecha: date
    hora: time
    responsable: str = Field(min_length=2, max_length=120)

class ReunionCrear(ReunionBase):
    pass

class ReunionActualizar(ReunionBase):
    pass

class ReunionRespuesta(ReunionBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
