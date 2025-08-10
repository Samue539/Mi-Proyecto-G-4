import csv

ARCHIVO_CAMPUS = "base_campus.csv"

def agregar_campus(nombre, direccion, telefono):
    # Código para agregar campus (como antes)
    pass

def mostrar_campus():
    # Código para mostrar campus
    pass

def menu_campus():
    while True:
        print("\n--- Menú Campus ---")
        print("1. Agregar Campus")
        print("2. Mostrar Campus")
        print("3. Volver")
        opcion = input("Selecciona una opción: ")
        if opcion == "1":
            nombre = input("Nombre del campus: ")
            direccion = input("Dirección: ")
            telefono = input("Teléfono: ")
            agregar_campus(nombre, direccion, telefono)
        elif opcion == "2":
            mostrar_campus()
        elif opcion == "3":
            break
        else:
            print("Opción no válida.")