from . import db  # Importa la instancia de la base de datos
from sqlalchemy.orm import Mapped, mapped_column, relationship  # Tipado moderno y relaciones ORM
from sqlalchemy import Integer, String, DECIMAL, Date, Boolean, Text, ForeignKey  # Tipos de columnas y llaves foráneas
from datetime import date  # Manejo de fechas


# Define la clase Producto que representa la tabla "productos"
class Producto(db.Model): 

    __tablename__ = "productos"  # Nombre de la tabla en la BD

    # ID del producto (clave primaria)
    producto_id: Mapped[int] = mapped_column( 
        Integer, 
        primary_key=True    
    ) 

    # Nombre del producto (obligatorio)
    nombre: Mapped[str] = mapped_column( 
        String(150), 
        nullable=False 
    ) 

    # Descripción del producto (opcional)
    descripcion: Mapped[str] = mapped_column( 
        Text, 
        nullable=True 
    ) 

    # Precio del producto (decimal con 2 decimales)
    precio: Mapped[float] = mapped_column( 
        DECIMAL(10, 2), 
        nullable=True 
    ) 

    # Stock mínimo requerido
    stock_min: Mapped[int] = mapped_column( 
        Integer, 
        nullable=False 
    ) 

    # Fecha de registro (por defecto la fecha actual)
    fecha_registro: Mapped[date] = mapped_column( 
        Date, 
        default=date.today 
    ) 

    # Indica si el producto está disponible (por defecto True)
    disponible: Mapped[bool] = mapped_column( 
        Boolean, 
        default=True 
    ) 

    # Llave foránea que conecta con la tabla categorias
    categoria_id: Mapped[int] = mapped_column(  
        Integer, 
        ForeignKey("categorias.categoria_id"),  # Relación con categorías
        nullable=False 
    ) 

    # Relación ORM con Categoria
    # Permite acceder a la categoría directamente desde el producto
    categoria = relationship("Categoria", backref="productos") 

    # Método que convierte el objeto Producto a diccionario (JSON)
    def to_dict(self): 
        return { 
            "id": self.producto_id, 
            "nombre": self.nombre, 
            "descripcion": self.descripcion, 
            # Convierte el decimal a float para JSON
            "precio": float(self.precio) if self.precio else None, 
            "stock_min": self.stock_min, 
            # Convierte la fecha a formato string
            "fecha_registro": self.fecha_registro.isoformat() if self.fecha_registro else None, 
            "disponible": self.disponible, 
            "categoria_id": self.categoria_id, 
            # Obtiene el nombre de la categoría gracias a la relación
            "categoria_nombre": self.categoria.categoria_nombre if self.categoria else None 
        }