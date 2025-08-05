# mod_inventario.py

from conexion import conectar_libreoffice, abrir_base_de_datos

RUTA_BASE = "/home/samueluide/Escritorio/MiProyecto/Proyecto terminado.odb"

# Iniciar conexión con LibreOffice y abrir la base de datos
context, desktop = conectar_libreoffice()
document = abrir_base_de_datos(desktop, RUTA_BASE)

def get_database_document():
    if document is None:
        raise Exception("Base de datos no conectada")
    return document

def ejecutar_consulta_sql(sql):
    base = get_database_document()
    conexion = base.DataSource.getConnection("", "")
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
    conexion = base.DataSource.getConnection("", "")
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

# Funciones para el inventario de equipos

def agregar_equipo(nombre, marca, modelo, fecha, estado, observacion):
    sql = f"INSERT INTO InventarioEquipos (nombre, marca, modelo, fecha, estado, observacion) VALUES ('{nombre}', '{marca}', '{modelo}', '{fecha}', '{estado}', '{observacion}')"
    return ejecutar_consulta_sql(sql)

def obtener_equipos():
    sql = "SELECT * FROM InventarioEquipos"
    return consultar_sql(sql)

def mostrar_equipos():
    equipos = obtener_equipos()
    if not equipos:
        print("No hay equipos registrados.")
        return
    print("\n--- Inventario de Equipos ---")
    for e in equipos:
        print(f"""
🛠️ Equipo:
- Nombre: {e['nombre']}
- Marca: {e['marca']}
- Modelo: {e['modelo']}
- Fecha: {e['fecha']}
- Estado: {e['estado']}
- Observación: {e['observacion']}
        """)

# Menú para agregar y mostrar equipos

def agregar_equipo_menu():
    print("\n--- Agregar al Inventario de Equipos ---")
    nombre = input("Nombre del electrodoméstico: ").strip().title()
    marca = input("Marca: ").strip().title()
    modelo = input("Modelo: ").strip()
    fecha = input("Fecha de compra (dd/mm/aaaa): ").strip()
    estado = input("Estado (Nuevo / Usado / Dañado): ").strip().capitalize()
    observacion = input("Observación: ").strip()
    exito = agregar_equipo(nombre, marca, modelo, fecha, estado, observacion)
    if exito:
        print("Equipo registrado correctamente.\n")
    else:
        print("Error al registrar equipo.\n")

def mostrar_equipos_menu():
    mostrar_equipos()