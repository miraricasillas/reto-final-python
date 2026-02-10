from pydantic import BaseModel, Field

class HeroeBase(BaseModel):
    nombre: str
    vida: int = Field(ge=1, le=10)
    mana: int = Field(ge=1, le=10)
    fisico: int = Field(ge=1, le=10)
    agilidad: int = Field(ge=1, le=10)

    class Config:
        from_attributes = True