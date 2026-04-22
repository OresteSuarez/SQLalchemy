from flask import Flask, jsonify #Importa Flask para crear la aplicación web
from flask_cors import CORS #Permite que otros sistemas (frontend) consuman la API sin bloqueos
from flasgger import Swagger # Permite documentar la API automáticamente (Swagger)
 
from app.models import db, Producto, Categoria, Entrada # Importa la base de datos y los modelos
from app.common import error_bp, Config                 # Importa configuración y manejo de errores
from app.controller import productos_bp, categoria_bp, entrada_bp, clientes_bp # Importa los blueprints (rutas)
 
# Crear aplicación 
app = Flask(__name__) 
 
# Configuración 
app.config.from_object(Config) # Carga la configuración (base de datos, etc.)
 
# Inicializar extensiones 
CORS(app) 
swagger = Swagger(app) 
db.init_app(app) # Inicializa la base de datos con la app
 
# Crear tablas automáticamente 
with app.app_context(): 
    db.create_all() 
 
# Ruta raíz 
@app.route("/", methods=["GET"]) 
def home(): 
    """ 
    Ruta de prueba para verificar que la API esté 
funcionando 
""" 
    return jsonify({"mensaje": "API funcionando correctamente"}), 200 
 
# Registrar blueprints 
app.register_blueprint(error_bp) 
app.register_blueprint(productos_bp) 
app.register_blueprint(categoria_bp) 
app.register_blueprint(entrada_bp) 
app.register_blueprint(clientes_bp)
 
if __name__ == "__main__": 
    app.run(host="0.0.0.0", port=5000, debug=True)