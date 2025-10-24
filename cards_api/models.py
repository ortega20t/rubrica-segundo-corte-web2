from pydantic import BaseModel

class Ciudad(BaseModel):
    id: int
    nombre: str

class Tipo(BaseModel):
    id: int
    nombre: str

class Carta(BaseModel):
    id: int
    nombre: str
    tipo: str
    nivel_poder: int
    ciudad_origen: str
    imagen_url: str
