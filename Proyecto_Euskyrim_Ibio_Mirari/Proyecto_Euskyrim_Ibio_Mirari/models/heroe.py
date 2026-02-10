from sqlalchemy import Column, Integer, String
from config.database import Base
from sqlalchemy.orm import relationship
from models.asociacion import heroe_equipo

class Heroe(Base):
    __tablename__="heroes"

    nombre = Column(String, primary_key=True)
    vida = Column(Integer, nullable=False)
    mana = Column(Integer, nullable=False)
    fisico = Column(Integer, nullable=False)
    agilidad = Column(Integer, nullable=False)

    equipos = relationship("Equipo", secondary=heroe_equipo, back_populates="heroes")