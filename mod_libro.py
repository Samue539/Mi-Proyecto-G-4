import csv
import os

ARCHIVO_LIBRO = "base_libro.csv"

def agregar_registro(fecha, tipo, descripcion, monto):
    archivo_existe = os.path.exists(ARCHIVO_LIBRO)
    try:
        with open(ARCHIVO_LIBRO, mode='a', newline='', encoding='latin-1') as archivo:
            campos = ['fecha', 'tipo', 'descripcion', 'monto']
            escritor = csv.DictWriter(archivo, fieldnames=campos)

            if not archivo_existe or os.path.getsize(ARCHIVO_LIBRO) == 0:
                escritor.writeheader()

            escritor.writerow({'fecha': fecha, 'tipo': tipo, 'descripcion': descripcion, 'monto': monto})
        print("Registro agregado correctamente.")
        return True
    except Exception as e:
        print(f"Error al agregar registro: {e}")
        return False

def mostrar_registros():
    try:
        with open(ARCHIVO_LIBRO, newline='', encoding='latin-1') as archivo:
            lector = csv.DictReader(archivo)
            print("\n--- Libro Contable ---")
            for fila in lector:
                print(f"- Fecha: {fila['fecha']} | Tipo: {fila['tipo']} | Descripción: {fila['descripcion']} | Monto: {fila['monto']}")
    except FileNotFoundError:
        print("No hay registros en el libro contable aún.")
    except Exception as e:
        print(f"Error al mostrar registros: {e}")

def menu_libro():
    while True:
        print("\n--- Menú Libro Contable ---")
        print("1. Agregar registro")
        print("2. Mostrar registros")
        print("3. Volver")
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            fecha = input("Fecha (dd/mm/aaaa): ").strip()
            tipo = input("Tipo de movimiento (Ingreso / Egreso): ").strip().capitalize()
            descripcion = input("Descripción: ").strip()
            monto = input("Monto: ").strip()
            agregar_registro(fecha, tipo, descripcion, monto)
        elif opcion == "2":
            mostrar_registros()
        elif opcion == "3":
            break
        else:
            print("Opción inválida. Intenta de nuevo.")