from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import get_db
from typing import List
from models.heroe import Heroe
from models.equipo import Equipo
from schemas.equipo import EquipoBase, EquipoResponse

router = APIRouter(
    prefix="/equipos",
    tags=["equipos"]
)

@router.post("/", response_model=EquipoResponse)
def crear_equipo(equipo: EquipoBase, db: Session = Depends(get_db)):
    db_equipo = Equipo(nombre=equipo.nombre,
                       heroe_1=equipo.heroe_1.capitalize(),
                       heroe_2=equipo.heroe_2.capitalize(),
                       heroe_3=equipo.heroe_3.capitalize(),
                       heroe_4=equipo.heroe_4.capitalize())

    hs = db.query(Heroe).all()
    heroes = []

    for h in hs:
        heroes.append(h.nombre)

    miembros = [equipo.heroe_1, equipo.heroe_2, equipo.heroe_3, equipo.heroe_4]

    for miembro in miembros:
        if miembro not in heroes:
            raise HTTPException(status_code=404, detail=f"Heroe {miembro} no registrado")

    db.add(db_equipo)
    db.commit()
    db.refresh(db_equipo)
    return db_equipo

@router.get("/", response_model=List[EquipoResponse])
def listar_equipos(db: Session = Depends(get_db)):
    equipos = db.query(Equipo).all()
    return equipos