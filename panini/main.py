from fastapi import FastAPI, HTTPException
from data import equipos, jugadores

app = FastAPI(
    title="API Álbum Panini 2026",
    description="Backend para organizar selecciones y jugadores del Mundial 2026.",
    version="1.0.0"
)
@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a la API del Álbum Panini Mundial 2026 ",
        "rutas": {
            "Listar equipos": "/equipos",
            "Ver equipo por ID": "/equipos/{id}",
            "Listar jugadores": "/jugadores",
            "Ver jugador por ID": "/jugadores/{id}"
        }
    }
@app.get("/equipos", summary="Listar todas las selecciones")
def listar_equipos():
    return equipos

@app.get("/equipos/{id}", summary="Ver detalle de un equipo")
def detalle_equipo(id: int):
    for equipo in equipos:
        if equipo.id == id:
            return equipo
    raise HTTPException(status_code=404, detail="Equipo no encontrado")

@app.get("/equipos/{id}/jugadores", summary="Listar jugadores de un equipo")
def listar_jugadores_equipo(id: int):
    jugadores_equipo = [j for j in jugadores if j.equipo_id == id]
    if not jugadores_equipo:
        raise HTTPException(status_code=404, detail="No hay jugadores para este equipo")
    return jugadores_equipo

@app.get("/jugadores/{id}", summary="Ver detalle de un jugador")
def detalle_jugador(id: int):
    for jugador in jugadores:
        if jugador.id == id:
            return jugador
    raise HTTPException(status_code=404, detail="Jugador no encontrado")
