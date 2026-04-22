# Importa el blueprint de manejo de errores desde el archivo error.py
from .error import error_bp

# Importa la clase de configuración desde config.py
# Esta clase normalmente contiene variables como conexión a BD, modo debug, etc.
from .config import Config


# Define qué elementos se exportan cuando se usa:
# from app.common import *
__all__ = ['error_bp']