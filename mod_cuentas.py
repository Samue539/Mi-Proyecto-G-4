# mod_cuentas.py
from conexion import conectar_libreoffice, abrir_base_de_datos

RUTA_BASE = "/home/samueluide/Escritorio/MiProyecto/Proyecto terminado.odb"

context, desktop = conectar_libreoffice()
document = None
if desktop:
    document = abrir_base_de_datos(desktop, RUTA_BASE)

def get_database_document():
    if document is None:
        raise Exception("Base de datos no conectada")
    return document

def ejecutar_consulta_sql(sql):
    base = get_database_document()
    conexion = base.DataSource.getConnection("", "", "")
    sentencia = conexion.createStatement()
    try:
        sentencia.executeUpdate(sql)
        conexion.close()
        return True
    except Exception as e:
        print(f"Error al ejecutar SQL: {e}")
        conexion.close()
        return False

def consultar_sql(sql):
    base = get_database_document()
    conexion = base.DataSource.getConnection("", "", "")
    consulta = conexion.createStatement()
    try:
        resultSet = consulta.executeQuery(sql)
        columnas = [resultSet.getMetaData().getColumnName(i) for i in range(1, resultSet.getMetaData().getColumnCount() + 1)]
        filas = []
        while resultSet.next():
            fila = {}
            for col in range(len(columnas)):
                fila[columnas[col]] = resultSet.getObject(col + 1)
            filas.append(fila)
        conexion.close()
        return filas
    except Exception as e:
        print(f"Error en consulta SQL: {e}")
        conexion.close()
        return []

def agregar_cuenta(nombre, fecha_hora):
    sql = f"""
    INSERT INTO cuentas_contables (nombre, fecha_hora)
    VALUES ('{nombre}', '{fecha_hora}')
    """
    return ejecutar_consulta_sql(sql)

def obtener_cuentas():
    sql = "SELECT * FROM cuentas_contables"
    return consultar_sql(sql)