from pydantic import BaseModel, EmailStr, ConfigDict, Field

class UsuarioCrear(BaseModel):
    nombre: str = Field(min_length=2, max_length=120)
    correo: EmailStr
    password: str = Field(min_length=8, max_length=128)

class UsuarioActualizar(BaseModel):
    nombre: str = Field(min_length=2, max_length=120)
    correo: EmailStr
    password: str = Field(min_length=8, max_length=128)

class UsuarioRespuesta(BaseModel):
    id: int
    nombre: str
    correo: EmailStr
    model_config = ConfigDict(from_attributes=True)
