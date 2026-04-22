from flask import jsonify, request, abort  # Importa herramientas para responder en JSON, leer datos de la petición y lanzar errores HTTP
from app.models import Categoria, db  # Importa el modelo Categoria y la instancia de la base de datos

# LISTAR CATEGORIAS 
def categoria_list(): 
    # Ejecuta una consulta para traer todas las categorías de la base de datos
    categorias = db.session.execute( 
        db.select(Categoria) 
    ).scalars().all() 

    # Convierte cada categoría a diccionario y la devuelve en formato JSON
    return jsonify([c.to_dict() for c in categorias]), 200 

# DETALLE CATEGORIA 
def categoria_detail(categoria_id): 
    # Busca una categoría por su ID
    categoria = db.session.get(Categoria, categoria_id) 

    # Si no existe, lanza error 404
    if not categoria: 
        abort(404, description="Categoría no encontrada")

    # Si existe, devuelve la categoría en formato JSON
    return jsonify(categoria.to_dict()), 200 

# CREAR CATEGORIA 
def categoria_add(): 
    # Obtiene los datos enviados en formato JSON
    data = request.get_json() 

    # Valida que sí se haya enviado información
    if not data: 
        abort(400, description="No se recibió información en formato JSON") 

    # Valida que el campo nombre esté presente
    if "nombre" not in data: 
        abort(400, description="El campo nombre es obligatorio") 

    # Crea una nueva categoría con los datos recibidos
    nueva_categoria = Categoria( 
        categoria_nombre=data["nombre"], 
        descripcion=data.get("descripcion")  # Usa descripción si viene, si no deja None
    ) 

    # Agrega la nueva categoría a la sesión
    db.session.add(nueva_categoria) 

    # Guarda los cambios en la base de datos
    db.session.commit() 

    # Devuelve la nueva categoría creada
    return jsonify(nueva_categoria.to_dict()), 201 

# ACTUALIZAR CATEGORIA 
def categoria_update(categoria_id): 
    # Obtiene los datos enviados en la petición
    data = request.get_json() 

    # Valida que se haya enviado JSON
    if not data: 
        abort(400, description="No se recibió información en formato JSON")

    # Busca la categoría por su ID
    categoria = db.session.get(Categoria, categoria_id) 

    # Si no existe, retorna error 404
    if not categoria: 

        abort(404, description="Categoría no encontrada") 

    # Actualiza el nombre si viene en los datos; si no, conserva el valor anterior
    categoria.categoria_nombre = data.get("nombre", categoria.categoria_nombre) 

    # Actualiza la descripción si viene en los datos; si no, conserva la anterior
    categoria.descripcion = data.get("descripcion", categoria.descripcion) 

    # Guarda los cambios en la base de datos
    db.session.commit() 

    # Retorna la categoría actualizada
    return jsonify(categoria.to_dict()), 200 

# ELIMINAR CATEGORIA 
def categoria_delete(categoria_id): 
    # Busca la categoría por ID
    categoria = db.session.get(Categoria, categoria_id) 

    # Si no existe, retorna error 404
    if not categoria: 
        abort(404, description="Categoría no encontrada") 

    # Elimina la categoría de la base de datos
    db.session.delete(categoria) 

    # Guarda los cambios
    db.session.commit() 

    # Retorna un mensaje confirmando la eliminación
    return jsonify({"mensaje": "Categoría eliminada correctamente"}), 200