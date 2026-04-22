from . import db 
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column # Importa tipos de SQLAlchemy
from sqlalchemy import Integer, String                            # Importa tipos de SQLAlchemy
from flask_sqlalchemy import SQLAlchemy 

# Define la clase Categoria que representa la tabla "categorias"
class Categoria(db.Model):

    # Nombre de la tabla en la base de datos
    __tablename__ = "categorias"

    # Columna ID de la categoría (clave primaria)
    categoria_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    ) 

    # Columna nombre de la categoría (único y obligatorio)
    categoria_nombre: Mapped[str] = mapped_column( 
        String(50),
        unique=True,
        nullable=False
    ) 

    # Columna descripción de la categoría (obligatoria)
    descripcion: Mapped[str] = mapped_column( 
        String(150),
        nullable=False
    ) 

    # Método que convierte el objeto a diccionario (JSON)
    def to_dict(self): 
        return { 
            "id": self.categoria_id,           # ID de la categoría
            "nombre": self.categoria_nombre,   # Nombre de la categoría
            "descripcion": self.descripcion    # Descripción
        }