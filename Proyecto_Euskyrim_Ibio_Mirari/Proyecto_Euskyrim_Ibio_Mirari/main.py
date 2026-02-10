from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy.orm import Session
from config.database import Base, engine, SessionLocal
from models.heroe import Heroe
from routers import heroe, equipo

def seed_heroes(db: Session):
    heroes_iniciales = [
        {"nombre": "Olenthero", "vida": 5, "mana": 1, "fisico": 8, "agilidad": 1},
        {"nombre": "Thorgin", "vida": 1, "mana": 9, "fisico": 1, "agilidad": 4},
        {"nombre": "Amalyria", "vida": 3, "mana": 7, "fisico": 2, "agilidad": 3},
        {"nombre": "Basajorn", "vida": 3, "mana": 2, "fisico": 5, "agilidad": 5},
        {"nombre": "Lamyreth", "vida": 2, "mana": 3, "fisico": 3, "agilidad": 7},
        {"nombre": "Sugarth", "vida": 4, "mana": 3, "fisico": 6, "agilidad": 2},
    ]

    for h in heroes_iniciales:
        existe = db.query(Heroe).filter(Heroe.nombre == h["nombre"]).first()
        if not existe:
            nuevo_heroe = Heroe(**h)
            db.add(nuevo_heroe)
    db.commit()

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        seed_heroes(db)
    finally:
        db.close()

    yield

    print("Apagando la aplicación...")

app = FastAPI(lifespan=lifespan)

app.include_router(heroe.router)
app.include_router(equipo.router)