from mod_campus import agregar_campus, mostrar_campus
from mod_inventario import agregar_equipo_menu, mostrar_equipos_menu
from mod_cuentas import agregar_cuenta, obtener_cuentas
from mod_libro import agregar_libro, obtener_registros_libro

def menu_campus():
    while True:
        print("\n--- Menú Campus ---")
        print("1. Agregar Campus")
        print("2. Mostrar Campus")
        print("3. Volver")
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            nombre = input("Nombre del campus: ").strip().title()
            direccion = input("Dirección: ").strip()
            telefono = input("Teléfono: ").strip()
            exito = agregar_campus(nombre, direccion, telefono)
            print("Campus agregado correctamente." if exito else "Error al agregar campus.")
        elif opcion == "2":
            mostrar_campus()
        elif opcion == "3":
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

def menu_inventario():
    while True:
        print("\n--- Menú Inventario de Equipos ---")
        print("1. Agregar equipo")
        print("2. Mostrar inventario")
        print("3. Volver")
        opcion = input("Selecciona una opción: ")
        if opcion == "1":
            agregar_equipo_menu()
        elif opcion == "2":
            mostrar_equipos_menu()
        elif opcion == "3":
            break
        else:
            print("Opción no válida.")

def menu_cuentas():
    while True:
        print("\n--- Menú Cuenta Contable ---")
        print("1. Agregar cuenta")
        print("2. Mostrar cuentas")
        print("3. Volver")
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            nombre = input("Nombre de la cuenta: ").strip().title()
            fecha_hora = input("Fecha y hora (dd/mm/aaaa hh:mm): ").strip()
            exito = agregar_cuenta(nombre, fecha_hora)
            print("Cuenta registrada." if exito else "Error al registrar cuenta.")
        elif opcion == "2":
            cuentas = obtener_cuentas()
            if not cuentas:
                print("No hay cuentas registradas.")
            else:
                for c in cuentas:
                    print(f"- Cuenta: {c['nombre']} | Fecha y hora: {c['fecha_hora']}")
        elif opcion == "3":
            break
        else:
            print("Opción no válida.")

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
            exito = agregar_libro(fecha, tipo, descripcion, monto)
            print("Registro añadido." if exito else "Error al añadir registro.")
        elif opcion == "2":
            registros = obtener_registros_libro()
            if not registros:
                print("No hay registros.")
            else:
                for r in registros:
                    print(f"- Fecha: {r['fecha']} | Tipo: {r['tipo']} | Descripción: {r['descripcion']} | Monto: {r['monto']}")
        elif opcion == "3":
            break
        else:
            print("Opción no válida.")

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
            menu_cuentas()
        elif opcion == "4":
            menu_libro()
        elif opcion == "5":
            print("¡Gracias por usar el sistema!")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    menu_principal()