from sqlalchemy import Table, Column, String, Integer, ForeignKey
from config.database import Base

heroe_equipo = Table(
    "heroe_equipo",
    Base.metadata,
    Column("heroe_nombre", String, ForeignKey("heroes.nombre"), primary_key=True),
    Column("equipo_id", Integer, ForeignKey("equipos.id"), primary_key=True)
)