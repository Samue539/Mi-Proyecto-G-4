# inventario.py
from mod_inventario import agregar_equipo, obtener_equipos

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
        print("Equipo registrado.\n")
    else:
        print("Error al registrar equipo.\n")

def mostrar_equipos_menu():
    equipos = obtener_equipos()
    print("\n--- Inventario de Equipos ---")
    if not equipos:
        print("No hay equipos registrados.")
        return
    for i, e in enumerate(equipos, 1):
        print(f"""
🛠️ Equipo #{i}
- Nombre: {e['nombre']}
- Marca: {e['marca']}
- Modelo: {e['modelo']}
- Fecha de Compra: {e['fecha']}
- Estado: {e['estado']}
- Observación: {e['observacion']}
        """)

def menu_equipos():
    while True:
        print("\n--- Menú Inventario de Equipos ---")
        print("1. Agregar equipo")
        print("2. Mostrar inventario")
        print("3. Volver")
        op = input("Opción: ")
        if op == "1":
            agregar_equipo_menu()
        elif op == "2":
            mostrar_equipos_menu()
        elif op == "3":
            break
        else:
            print(" Opción no válida.")