from fastapi import FastAPI, HTTPException
from data import cartas, tipos, ciudades

# Crear la aplicación
app = FastAPI(
    title="API Cards & Cards",
    description="Backend para un juego de cartas estilo Magic o Yu-Gi-Oh.",
    version="1.0.0"
)


@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a la API de Cards & Cards ",
        "rutas": {
            "Listar cartas": "/cartas",
            "Ver carta por ID": "/cartas/{id}",
            "Listar tipos": "/tipos",
            "Listar ciudades": "/ciudades"
        }
    }

@app.get("/cartas", summary="Listar todas las cartas")
def listar_cartas():
    return cartas

@app.get("/cartas/{id}", summary="Obtener una carta por ID")
def obtener_carta(id: int):
    for carta in cartas:
        if carta.id == id:
            return carta
    raise HTTPException(status_code=404, detail="Carta no encontrada")


@app.get("/tipos", summary="Listar tipos de cartas")
def listar_tipos():
    return tipos


@app.get("/ciudades", summary="Listar ciudades de origen")
def listar_ciudades():
    return ciudades
