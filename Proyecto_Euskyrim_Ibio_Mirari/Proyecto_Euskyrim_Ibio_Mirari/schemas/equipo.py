from pydantic import BaseModel

class EquipoBase(BaseModel):
    nombre: str
    heroe_1: str
    heroe_2: str
    heroe_3: str
    heroe_4: str

    class Config:
        from_attributes = True

class EquipoCreate(EquipoBase):
    pass

class EquipoResponse(EquipoBase):
    id: int