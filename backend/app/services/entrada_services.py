from flask import jsonify, request, abort  # Permite enviar respuestas JSON, leer datos y manejar errores HTTP
from app.models import Entrada, Producto, db  # Importa los modelos Entrada, Producto y la base de datos

# LISTAR ENTRADAS
def entrada_list(): 
    # Ejecuta una consulta para obtener todas las entradas
    entradas = db.session.execute(
        db.select(Entrada)
    ).scalars().all()

    # Convierte cada entrada a diccionario y la retorna como JSON
    return jsonify([e.to_dict() for e in entradas]), 200

# DETALLE ENTRADA
def entrada_detail(entrada_id): 
    # Busca una entrada específica por su ID
    entrada = db.session.get(Entrada, entrada_id)

    # Si no existe, lanza un error 404
    if not entrada:
        abort(404, description="Entrada no encontrada")

    # Retorna la entrada encontrada
    return jsonify(entrada.to_dict()), 200

# CREAR ENTRADA
def entrada_add(): 
    # Obtiene los datos enviados en formato JSON
    data = request.get_json()

    # Valida que sí se haya enviado información
    if not data:
        abort(400, description="No se recibió información en formato JSON")

    # Define los campos obligatorios
    required_fields = ["entra_producto_id", "entra_cantidad"]

    # Verifica que todos los campos obligatorios estén presentes
    for field in required_fields:
        if field not in data:
            abort(400, description=f"Falta el campo obligatorio: {field}")

    # VALIDACIÓN DE RELACIÓN
    # Verifica que el producto exista antes de crear la entrada
    producto = db.session.get(Producto, data["entra_producto_id"])

    if not producto:
        abort(400, description="El producto no existe")

    # Crea una nueva entrada con los datos recibidos
    nueva_entrada = Entrada(
        entra_producto_id=data["entra_producto_id"],
        entra_cantidad=data["entra_cantidad"],
        entra_stand=data.get("entra_stand"),        # Opcional
        entra_ubicacion=data.get("entra_ubicacion"),# Opcional
        entra_factura=data.get("entra_factura")     # Opcional
    )

    # Agrega la entrada a la sesión de la base de datos
    db.session.add(nueva_entrada)

    # Guarda los cambios
    db.session.commit()

    # Retorna la nueva entrada creada
    return jsonify(nueva_entrada.to_dict()), 201

# ACTUALIZAR ENTRADA
def entrada_update(entrada_id): 
    # Obtiene los datos enviados
    data = request.get_json()

    # Valida que se haya enviado JSON
    if not data:
        abort(400, description="No se recibió información en formato JSON")

    # Busca la entrada por ID
    entrada = db.session.get(Entrada, entrada_id)

    # Si no existe, error 404
    if not entrada:
        abort(404, description="Entrada no encontrada")

    # Actualiza solo los campos que vienen en la petición
    entrada.entra_cantidad = data.get("entra_cantidad", entrada.entra_cantidad)
    entrada.entra_stand = data.get("entra_stand", entrada.entra_stand)
    entrada.entra_ubicacion = data.get("entra_ubicacion", entrada.entra_ubicacion)
    entrada.entra_factura = data.get("entra_factura", entrada.entra_factura)

    # Guarda los cambios
    db.session.commit()

    # Retorna la entrada actualizada
    return jsonify(entrada.to_dict()), 200

# ELIMINAR ENTRADA
def entrada_delete(entrada_id): 
    # Busca la entrada por ID
    entrada = db.session.get(Entrada, entrada_id)

    # Si no existe, error 404
    if not entrada:
        abort(404, description="Entrada no encontrada")

    # Elimina la entrada
    db.session.delete(entrada)

    # Guarda cambios en la base de datos
    db.session.commit()

    # Retorna confirmación
    return jsonify({"mensaje": "Entrada eliminada correctamente"}), 200