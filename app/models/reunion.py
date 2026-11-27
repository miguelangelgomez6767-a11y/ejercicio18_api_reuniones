from sqlalchemy import String, Integer, Text, Date, Time
from sqlalchemy.orm import Mapped, mapped_column
from datetime import date, time
from app.database.conexion import Base

class Reunion(Base):
    __tablename__ = "reuniones"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nombre: Mapped[str] = mapped_column(String(150), nullable=False)
    descripcion: Mapped[str] = mapped_column(Text, nullable=False)
    lugar: Mapped[str] = mapped_column(String(150), nullable=False)
    fecha: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    hora: Mapped[time] = mapped_column(Time, nullable=False)
    responsable: Mapped[str] = mapped_column(String(120), nullable=False)
