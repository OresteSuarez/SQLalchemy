import pymysql
class Config:
    #Datos de conexión para MYSQL (ajusta según tus credenciales)
    USER = 'root'               #Usuario de MYSQL
    PASSWORD = ''               #Contraseña de MYSQL
    HOST = 'localhost'          #Host donde corre MYSQL (Localhost por defecto)
    DATABASE = 'db_products'    #Nombre de la base de datos

    #URL de connexión para SQLALchemy usando el conector PyMySQL
    SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{USER}:{PASSWORD}@{HOST}/{DATABASE}'

    #Desactiva el rastreo de modificaciones para evitar abvertencias
    SQLALCHEMY_TRACK_MODIFICATIONS = False