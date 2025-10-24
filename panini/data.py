from models import Equipo, Jugador

equipos = [
    Equipo(id=1, pais="Brasil", confederacion="CONMEBOL", campeonatos=5),
    Equipo(id=2, pais="Francia", confederacion="UEFA", campeonatos=2,),
]

jugadores = [
    Jugador(id=1, nombre="Kylian Mbappé", edad=26, equipo_id=2, url_imagen="https://publish.realmadrid.com/content/dam/portals/realmadrid-com/es-es/sports/football/3kq9cckrnlogidldtdie2fkbl/players/mbappe/assets/2025%20MBAPPE_550x650.png", dribling=95, velocidad=97, regate=93, disparo=90),
    Jugador(id=2, nombre="Vinícius Jr", edad=25, equipo_id=1, url_imagen=" https://publish.realmadrid.com/content/dam/portals/realmadrid-com/es-es/sports/football/3kq9cckrnlogidldtdie2fkbl/players/vinicius-paixao-de-oliveira-junior-/assets/2025%20VINICIUS_550x650.png", dribling=96, velocidad=98, regate=94, disparo=85),
    Jugador(id=3, nombre="Casemiro", edad=33, equipo_id=1, url_imagen="", dribling=78, velocidad=70, regate=75, disparo=82),
]
