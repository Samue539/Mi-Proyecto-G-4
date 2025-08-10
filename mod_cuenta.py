import csv
import os

ARCHIVO_CUENTA = "base_cuenta.csv"

def agregar_cuenta(nombre, fecha_hora):
    archivo_existe = os.path.exists(ARCHIVO_CUENTA)
    try:
        with open(ARCHIVO_CUENTA, mode='a', newline='', encoding='latin-1') as archivo:
            campos = ['nombre', 'fecha_hora']
            escritor = csv.DictWriter(archivo, fieldnames=campos)

            if not archivo_existe or os.path.getsize(ARCHIVO_CUENTA) == 0:
                escritor.writeheader()

            escritor.writerow({'nombre': nombre, 'fecha_hora': fecha_hora})
        print("Cuenta agregada correctamente.")
        return True
    except Exception as e:
        print(f"Error al agregar cuenta: {e}")
        return False

def mostrar_cuentas():
    try:
        with open(ARCHIVO_CUENTA, newline='', encoding='latin-1') as archivo:
            lector = csv.DictReader(archivo)
            print("\n--- Cuentas Contables ---")
            for fila in lector:
                print(f"- {fila['nombre']} | {fila['fecha_hora']}")
    except FileNotFoundError:
        print("No hay registros de cuentas aún.")
    except Exception as e:
        print(f"Error al mostrar cuentas: {e}")

def menu_cuenta():
    while True:
        print("\n--- Menú Cuenta Contable ---")
        print("1. Agregar Cuenta")
        print("2. Mostrar Cuentas")
        print("3. Volver")
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            nombre = input("Nombre de la cuenta: ").strip().title()
            fecha_hora = input("Fecha y hora (dd/mm/aaaa hh:mm): ").strip()
            agregar_cuenta(nombre, fecha_hora)
        elif opcion == "2":
            mostrar_cuentas()
        elif opcion == "3":
            break
        else:
            print("Opción inválida. Intenta de nuevo.")