from . import db
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String

# Define la clase Cliente que representa la tabla "clientes"
class Cliente(db.Model):

    # Nombre de la tabla en la base de datos
    __tablename__ = "clientes"

    # Columna ID del cliente (clave primaria)
    cliente_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    # Columna nombre del cliente (obligatoria)
    cliente_nombre: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Columna email del cliente (único y obligatorio)
    cliente_email: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        unique=True
    )

    # Columna teléfono del cliente (obligatoria)
    cliente_telefono: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    # Método que convierte el objeto Cliente a diccionario (JSON)
    def to_dict(self):
        return {
            "id": self.cliente_id,            # ID del cliente
            "nombre": self.cliente_nombre,    # Nombre del cliente
            "email": self.cliente_email,      # Email del cliente
            "telefono": self.cliente_telefono # Teléfono del cliente
        }