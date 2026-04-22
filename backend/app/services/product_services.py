from flask import jsonify, request, abort  # Permite responder en JSON, recibir datos y manejar errores HTTP
from app.models import Producto, Categoria, db  # Importa los modelos y la base de datos

# LISTAR PRODUCTOS
def product_list(): 
    # Consulta todos los productos de la base de datos
    productos = db.session.execute(
        db.select(Producto)
    ).scalars().all()

    # Convierte cada producto a diccionario y lo retorna en JSON
    return jsonify([p.to_dict() for p in productos]), 200 

# DETALLE PRODUCTO
def product_detail(producto_id): 
    # Busca un producto por su ID
    producto = db.session.get(Producto, producto_id) 

    # Si no existe, lanza error 404
    if not producto: 
        abort(404, description="Producto no encontrado") 

    # Retorna el producto encontrado
    return jsonify(producto.to_dict()), 200 

# CREAR PRODUCTO
def product_add(): 
    # Obtiene los datos enviados en formato JSON
    data = request.get_json() 

    # Valida que se haya enviado información
    if not data: 
        abort(400, description="No se recibió información en formato JSON") 

    # Campos obligatorios
    required_fields = ["nombre", "precio", "categoria_id"] 

    # Verifica que todos los campos estén presentes
    for field in required_fields: 
        if field not in data: 
            abort(400, description=f"Falta el campo obligatorio: {field}") 

    # VALIDACIÓN DE PRECIO
    # Verifica que el precio sea numérico y mayor a 0
    if not isinstance(data["precio"], (int, float)) or data["precio"] <= 0: 
        return jsonify({"mensaje": "El precio debe ser un número mayor a cero"}), 422 

    # VALIDACIÓN DE RELACIÓN
    # Verifica que la categoría exista
    categoria = db.session.get(Categoria, data["categoria_id"]) 

    if not categoria: 
        abort(400, description="La categoría no existe") 

    # Crea un nuevo producto con los datos recibidos
    nuevo_producto = Producto( 
        nombre=data["nombre"], 
        descripcion=data.get("descripcion"), 
        precio=data["precio"], 
        categoria_id=data["categoria_id"], 
        disponible=data.get("disponible", True),  # Por defecto True
        stock_min=data.get("stock_min") 
    ) 

    # Agrega el producto a la sesión
    db.session.add(nuevo_producto) 

    # Guarda los cambios en la base de datos
    db.session.commit() 

    # Retorna el producto creado
    return jsonify(nuevo_producto.to_dict()), 201 

# ACTUALIZAR PRODUCTO
def product_update(producto_id): 
    # Obtiene los datos enviados
    data = request.get_json() 

    # Valida que se haya enviado JSON
    if not data: 
        abort(400, description="No se recibió información en formato JSON") 

    # Busca el producto por ID
    producto = db.session.get(Producto, producto_id)  

    # Si no existe, error 404
    if not producto: 
        abort(404, description="Producto no encontrado") 

    # VALIDACIÓN DE PRECIO (si se envía)
    if "precio" in data: 
        if not isinstance(data["precio"], (int, float)) or data["precio"] <= 0: 
            abort(422, description="El precio debe ser mayor a cero") 

    # ACTUALIZACIÓN PARCIAL
    # Solo actualiza los campos que vienen en la petición
    producto.nombre = data.get("nombre", producto.nombre) 
    producto.descripcion = data.get("descripcion", producto.descripcion) 
    producto.precio = data.get("precio", producto.precio) 
    producto.disponible = data.get("disponible", producto.disponible) 
    producto.stock_min = data.get("stock_min", producto.stock_min) 

    # VALIDAR CAMBIO DE CATEGORÍA
    if "categoria_id" in data: 
        categoria = db.session.get(Categoria, data["categoria_id"]) 

        if not categoria: 
            abort(400, description="La categoría no existe") 

        producto.categoria_id = data["categoria_id"] 

    # Guarda los cambios
    db.session.commit() 

    # Retorna el producto actualizado
    return jsonify(producto.to_dict()), 200 

# ELIMINAR PRODUCTO
def product_delete(producto_id): 
    # Busca el producto por ID
    producto = db.session.get(Producto, producto_id) 

    # Si no existe, error 404
    if not producto: 
        abort(404, description="Producto no encontrado") 

    # Elimina el producto
    db.session.delete(producto) 

    # Guarda los cambios
    db.session.commit() 

    # Retorna mensaje de confirmación
    return jsonify({"mensaje": "Producto eliminado exitosamente"}), 200