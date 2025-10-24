from models import Carta, Ciudad, Tipo


ciudades = [
    Ciudad(id=1, nombre="Atlantis"),
    Ciudad(id=2, nombre="Volcania"),
    Ciudad(id=3, nombre="Airelia"),
]

tipos = [
    Tipo(id=1, nombre="Fuego"),
    Tipo(id=2, nombre="Agua"),
    Tipo(id=3, nombre="Tierra"),
    Tipo(id=4, nombre="Aire"),
]

cartas = [
    Carta(id=1, nombre="Dragón Ígneo", tipo="Fuego", nivel_poder=95, ciudad_origen="Volcania", imagen_url="https://i.imgur.com/dragon.png"),
    Carta(id=2, nombre="Guerrero Marino", tipo="Agua", nivel_poder=88, ciudad_origen="Atlantis", imagen_url="https://i.imgur.com/marino.png"),
    Carta(id=3, nombre="Gólem de Roca", tipo="Tierra", nivel_poder=90, ciudad_origen="Montaria", imagen_url="https://i.imgur.com/golem.png"),
]
