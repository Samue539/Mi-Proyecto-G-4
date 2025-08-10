import csv

ARCHIVO_INVENTARIO = "base_inventario.csv"

def agregar_equipo(nombre, descripcion, cantidad):
    archivo_existe = csv.path.exists(ARCHIVO_INVENTARIO)
    try:
        with open(ARCHIVO_INVENTARIO, mode='a', newline='', encoding='latin-1') as archivo:
            campos = ['nombre', 'descripcion', 'cantidad']
            escritor = csv.DictWriter(archivo, fieldnames=campos)

            # Si no existe o está vacío, escribe la cabecera
            if not archivo_existe or csv.path.getsize(ARCHIVO_INVENTARIO) == 0:
                escritor.writeheader()

            escritor.writerow({'nombre': nombre, 'descripcion': descripcion, 'cantidad': cantidad})
        print("Equipo agregado correctamente.")
        return True
    except Exception as e:
        print(f"Error al agregar equipo: {e}")
        return False

def mostrar_inventario():
    try:
        with open(ARCHIVO_INVENTARIO, newline='', encoding='latin-1') as archivo:
            lector = csv.DictReader(archivo)
            print("\n--- Inventario de Equipos ---")
            for fila in lector:
                print(f"- {fila['nombre']} | {fila['descripcion']} | {fila['cantidad']}")
    except FileNotFoundError:
        print("No hay registros de inventario aún.")
    except Exception as e:
        print(f"Error al mostrar inventario: {e}")

def menu_inventario():
    while True:
        print("\n--- Menú Inventario ---")
        print("1. Agregar Equipo")
        print("2. Mostrar Inventario")
        print("3. Volver")
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            nombre = input("Nombre del equipo: ").strip().title()
            descripcion = input("Descripción: ").strip()
            cantidad = input("Cantidad: ").strip()
            agregar_equipo(nombre, descripcion, cantidad)
        elif opcion == "2":
            mostrar_inventario()
        elif opcion == "3":
            break
        else:
            print("Opción inválida. Intenta de nuevo.")