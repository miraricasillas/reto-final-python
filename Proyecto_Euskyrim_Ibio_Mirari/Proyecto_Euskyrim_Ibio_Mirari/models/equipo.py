from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from config.database import Base
from models.asociacion import heroe_equipo


class Equipo(Base):
    __tablename__ = "equipos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String)
    heroe_1 = Column(String)
    heroe_2 = Column(String)
    heroe_3 = Column(String)
    heroe_4 = Column(String)

    heroes = relationship("Heroe", secondary=heroe_equipo, back_populates="equipos")
