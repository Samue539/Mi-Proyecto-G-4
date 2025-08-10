import csv
from mod_campus import menu_campus
from mod_inventario import menu_inventario
from mod_cuenta import menu_cuenta
from mod_libro import menu_libro

# ====== Conexión a la "base de datos" (archivos CSV) ======
def conectar_base(nombre_archivo):
    try:
        with open(nombre_archivo, newline="", encoding="latin-1") as archivo:
            next(csv.reader(archivo))  # Solo para probar acceso
        print(f"✅ Conexión exitosa a {nombre_archivo}")
        return True
    except FileNotFoundError:
        print(f"❌ No se encontró {nombre_archivo}")
        return False
    except Exception as e:
        print(f"⚠ Error al conectar: {e}")
        return False

def mostrar_datos(nombre_archivo):
    try:
        with open(nombre_archivo, newline='', encoding='latin-1') as archivo:
            lector = csv.DictReader(archivo)
            print(f"\nDatos en {nombre_archivo}:")
            for fila in lector:
                print(fila)
    except Exception as e:
        print(f"Error al mostrar datos de {nombre_archivo}: {e}")

# ====== Menú principal ======
def menu_principal():
    while True:
        print("\n==== SISTEMA DE GESTIÓN DEL BAR INTESUD ====")
        print("1. Gestión Campus")
        print("2. Inventario de Equipos")
        print("3. Cuenta Contable")
        print("4. Libro Contable")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")
        if opcion == "1":
            menu_campus()
        elif opcion == "2":
            menu_inventario()
        elif opcion == "3":
            menu_cuenta()
        elif opcion == "4":
            menu_libro()
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    archivos = [
       "/home/samueluide/Documentos/MiProyecto 12/base_campus.csv",
        "/home/samueluide/Documentos/MiProyecto 12/base_inventario.csv",
        "/home/samueluide/Documentos/MiProyecto 12/base_cuenta.csv",
        "/home/samueluide/Documentos/MiProyecto 12/base_libro.csv"
    ]

    for archivo in archivos:
        if conectar_base(archivo):
            mostrar_datos(archivo)

    menu_principal()