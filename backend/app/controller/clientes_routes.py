from flask import Blueprint 
from flasgger import swag_from 
from app.services import ( 
    clientes_list, 
    clientes_detail, 
    clientes_add, 
    clientes_update, 
    clientes_delete 
) 
 
clientes_bp = Blueprint("clientes", __name__)# LISTAR CLIENTES
@swag_from({ 
    "summary": "Consulta general de clientes", 
    "responses": { 
        200: {"description": "Lista de clientes"}, 
        404: {"description": "No se encontraron clientes"} 
    } 
}) 
@clientes_bp.route("/clientes", methods=["GET"]) 
def get_clientes_list(): 
    return clientes_list() 
 
# DETALLE CLIENTES
@swag_from({ 
    "summary": "Consulta individual de clientes", 
    "parameters": [ 
        { 
            "name": "cliente_id", 
            "in": "path", 
            "type": "integer", 
            "required": True, 
            "description": "ID del cliente", 
            "example": 1 
        } 
    ], 
    "responses": { 
        200: {"description": "Detalles del cliente"}, 
        404: {"description": "Cliente no encontrado"} 
    } 
}) 
@clientes_bp.route("/clientes/<int:cliente_id>", 
methods=["GET"])
def get_clientes_detail(cliente_id): 
    return clientes_detail(cliente_id) 
 
# CREAR CLIENTE
@swag_from({
    "summary": "Registro de cliente",
    "parameters": [
        {
            "name": "body",
            "in": "body",
            "required": True,
            "schema": {
                "type": "object",
                "required": ["nombre", "email", "telefono"],
                "properties": {
                    "nombre": {
                        "type": "string",
                        "example": "Juan Perez"
                    },
                    "email": {
                        "type": "string",
                        "example": "juan@gmail.com"
                    },
                    "telefono": {
                        "type": "string",
                        "example": "3001234567"
                    }
                }
            }
        }
    ],
    "responses": {
        201: {"description": "Cliente creado correctamente"},
        400: {"description": "Error en el registro"}
    }
})
@clientes_bp.route("/clientes", methods=["POST"])
def get_cliente_add():
    return clientes_add()
 
# ACTUALIZAR CLIENTE
@clientes_bp.route("/clientes/<int:cliente_id>", 
methods=["PUT"]) 
def get_cliente_update(cliente_id): 
    return clientes_update(cliente_id) 
 
# ELIMINAR CLIENTE
@clientes_bp.route("/clientes/<int:cliente_id>", 
methods=["DELETE"]) 
def get_cliente_delete(cliente_id): 
    return clientes_delete(cliente_id)