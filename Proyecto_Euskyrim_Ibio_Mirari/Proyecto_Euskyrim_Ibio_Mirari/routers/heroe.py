from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import get_db
from models.heroe import Heroe
from schemas.heroe import HeroeBase

router = APIRouter(
    prefix="/heroes",
    tags=["heroes"]
)

@router.get("/", response_model=List[HeroeBase])
def listar_heroes(db: Session = Depends(get_db)):
    heroes = db.query(Heroe).all()
    return heroes

@router.get("/{heroe}", response_model=HeroeBase)
def get_heroe(heroe_nombre: str, db: Session = Depends(get_db)):
    heroe = db.query(Heroe).filter(Heroe.nombre == heroe_nombre).first()

    if not heroe:
        raise HTTPException(status_code=404, detail="Heroe no encontrado")
    return heroe

@router.put("/{heroe}", response_model=HeroeBase)
def bendicion(heroe_nombre: str,p_vida: int, p_mana: int, p_fisico: int, p_agilidad: int, db:Session=Depends(get_db)):
    heroe = db.query(Heroe).filter(Heroe.nombre == heroe_nombre).first()

    if not heroe:
        raise HTTPException(status_code=404, detail="Heroe no encontrado")

    p_total = p_vida + p_mana + p_fisico + p_agilidad

    if p_total <= 5:
        heroe.vida += p_vida
        heroe.mana += p_mana
        heroe.fisico += p_fisico
        heroe.agilidad += p_agilidad
    else:
        raise HTTPException(status_code=400, detail="La bendicion solo consta de 5 puntos")

    db.commit()
    db.refresh(heroe)
    return heroe