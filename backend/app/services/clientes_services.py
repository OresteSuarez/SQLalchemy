from flask import jsonify, request, abort  # Herramientas para responder en JSON, recibir datos y manejar errores
from app.models.clientes import Cliente  # Importa el modelo Cliente
from app.models import db  # Importa la instancia de la base de datos

# LISTAR CLIENTES
def clientes_list():
    # Consulta todos los clientes en la base de datos
    clientes = Cliente.query.all()

    # Si no hay clientes, devuelve mensaje de error
    if not clientes:
        return jsonify({"mensaje": "No hay clientes"}), 404

    # Convierte cada cliente a diccionario y lo devuelve en JSON
    return jsonify([cliente.to_dict() for cliente in clientes]), 200

# DETALLE CLIENTE
def clientes_detail(cliente_id):
    # Busca un cliente por su ID
    cliente = Cliente.query.get(cliente_id)

    # Si no existe, devuelve error
    if not cliente:
        return jsonify({"mensaje": "Cliente no encontrado"}), 404

    # Devuelve el cliente en formato JSON
    return jsonify(cliente.to_dict()), 200

# CREAR CLIENTE
def clientes_add():
    # Obtiene los datos enviados en formato JSON
    data = request.get_json()

    try:
        # Crea un nuevo cliente con los datos recibidos
        nuevo_cliente = Cliente(
            cliente_nombre=data["nombre"],
            cliente_email=data["email"],
            cliente_telefono=data["telefono"]
        )

        # Agrega el cliente a la sesión
        db.session.add(nuevo_cliente)

        # Guarda los cambios en la base de datos
        db.session.commit()

        # Devuelve mensaje de éxito y el cliente creado
        return jsonify({
            "mensaje": "Cliente creado correctamente",
            "cliente": nuevo_cliente.to_dict()
        }), 201

    except Exception as e:
        # Si ocurre un error, deshace los cambios
        db.session.rollback()

        # Devuelve el error
        return jsonify({
            "error": "Error al crear cliente",
            "detalle": str(e)
        }), 400

# ACTUALIZAR CLIENTE
def clientes_update(cliente_id):
    # Busca el cliente por ID
    cliente = Cliente.query.get(cliente_id)

    # Si no existe, devuelve error
    if not cliente:
        return jsonify({"mensaje": "Cliente no encontrado"}), 404

    # Obtiene los datos enviados
    data = request.get_json()

    try:
        # Actualiza los campos solo si vienen en la petición
        cliente.cliente_nombre = data.get("nombre", cliente.cliente_nombre)
        cliente.cliente_email = data.get("email", cliente.cliente_email)
        cliente.cliente_telefono = data.get("telefono", cliente.cliente_telefono)

        # Guarda los cambios
        db.session.commit()

        # Devuelve confirmación
        return jsonify({
            "mensaje": "Cliente actualizado correctamente",
            "cliente": cliente.to_dict()
        }), 200

    except Exception as e:
        # Si hay error, revierte cambios
        db.session.rollback()

        return jsonify({
            "error": "Error al actualizar cliente",
            "detalle": str(e)
        }), 400

# ELIMINAR CLIENTE
def clientes_delete(cliente_id):
    # Busca el cliente por ID
    cliente = Cliente.query.get(cliente_id)

    # Si no existe, devuelve error
    if not cliente:
        return jsonify({"mensaje": "Cliente no encontrado"}), 404

    try:
        # Elimina el cliente
        db.session.delete(cliente)

        # Guarda cambios en la base de datos
        db.session.commit()

        # Devuelve mensaje de éxito
        return jsonify({
            "mensaje": "Cliente eliminado correctamente"
        }), 200

    except Exception as e:
        # Si ocurre error, revierte cambios
        db.session.rollback()

        return jsonify({
            "error": "Error al eliminar cliente",
            "detalle": str(e)
        }), 400