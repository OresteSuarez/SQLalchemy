from . import db  # Importa la instancia de la base de datos
from datetime import date  # Importa la fecha actual
from sqlalchemy.orm import Mapped, mapped_column, relationship  # Tipado y relaciones ORM
from sqlalchemy import Integer, String, Date, ForeignKey  # Tipos de columnas y llave foránea
from flask_sqlalchemy import SQLAlchemy  # Librería para manejar la BD con Flask

# Define la clase Entrada que representa la tabla "entradas"
class Entrada(db.Model): 

    __tablename__ = "entradas"  # Nombre de la tabla en la BD

    # ID de la entrada (clave primaria)
    entra_id: Mapped[int] = mapped_column( 
        Integer, 
        primary_key=True 
    ) 

    # Llave foránea que conecta con la tabla productos
    entra_producto_id: Mapped[int] = mapped_column( 
        Integer, 
        ForeignKey("productos.producto_id"),   # Relación con productos
        nullable=False 
    ) 

    # Cantidad de productos ingresados
    entra_cantidad: Mapped[int] = mapped_column( 
        Integer, 
        nullable=False 
    ) 

    # Número de factura
    entra_factura: Mapped[str] = mapped_column( 
        String(100), 
        nullable=False 
    ) 

    # Ubicación específica (stand)
    entra_stand: Mapped[str] = mapped_column( 
        String(50), 
        nullable=False 
    ) 

    # Ubicación general (bodega)
    entra_ubicacion: Mapped[str] = mapped_column( 
        String(100), 
        nullable=False 
    ) 

    # Fecha de la entrada (por defecto hoy)
    entra_fecha: Mapped[date] = mapped_column( 
        Date,
        default=date.today 
    ) 

    # Relación con la tabla Producto
    producto = relationship("Producto", backref="entradas")  # Permite acceder al producto desde Entrada

    # Convierte el objeto a diccionario (JSON)
    def to_dict(self): 
        return { 
            "id": self.entra_id,
            "producto_id": self.entra_producto_id,
            "producto_nombre": self.producto.nombre if self.producto else None, 
            "cantidad": self.entra_cantidad,
            "factura": self.entra_factura,
            "stand": self.entra_stand,
            "ubicacion": self.entra_ubicacion,
            "fecha": self.entra_fecha.isoformat() if self.entra_fecha else None 
        }