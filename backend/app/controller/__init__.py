from .product_routes import productos_bp
from .categoria_routes import categoria_bp
from .entrada_routes import entrada_bp
from .clientes_routes import clientes_bp

# Define qué elementos se exportan cuando se usa:
# from app.controller import *
__all__ = [
    "productos_bp",
    "categoria_bp",
    "entrada_bp",
    "clientes_bp",
]