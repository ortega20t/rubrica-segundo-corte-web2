from cards_api.models import Base
from cards_api.data import engine

# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)

print("Base de datos inicializada correctamente.")
