from pydantic import BaseModel

class Equipo(BaseModel):
    id: int
    pais: str
    confederacion: str
    campeonatos: int
    escudo_url: str

class Jugador(BaseModel):
    id: int
    nombre: str
    edad: int
    equipo_id: int
    url_imagen: str
    dribling: int
    velocidad: int
    regate: int
    disparo: int
