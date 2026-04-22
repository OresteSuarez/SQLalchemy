# Importa la clase principal de SQLAlchemy para manejar la base de datos
from flask_sqlalchemy import SQLAlchemy
# Importa la clase base moderna para definir modelos con tipado
from sqlalchemy.orm import DeclarativeBase
# Define una clase base personalizada para los modelos
class Base(DeclarativeBase):
    pass


# Crea la instancia de la base de datos
# model_class=Base indica que todos los modelos usarán esa clase base
db = SQLAlchemy(model_class=Base)


# Importa los modelos del sistema
# Esto permite que SQLAlchemy los registre automáticamente
from .producto import Producto
from .categoria import Categoria
from .entrada import Entrada
from .clientes import Cliente


# Define qué elementos se exportan cuando se usa:
# from app.models import *
_all__ = [
    "db",         # Instancia de la base de datos
    "Producto",   # Modelo de productos
    "Categoria",  # Modelo de categorías
    "Entrada",    # Modelo de entradas
    "Cliente"     # Modelo de clientes
]