from Modulos.Datos import eliminar, salir, registrar,menu_actualizar_producto,menu_listar

def menu_principal():
    # Diccionario de funciones
    opciones = {
        '1': menu_listar,
        '2': registrar,
        '3': menu_actualizar_producto,
        '4': eliminar,
        '5': salir
    }

    while True:
        print("\n" + "╔" + "═" * 32 + "╗")
        print("║   📦 GESTIÓN DE INVENTARIO     ║")
        print("╠" + "═" * 32 + "╣")
        print("║  1. 📋 Listar productos        ║")
        print("║  2. ✨ Registrar producto      ║")
        print("║  3. 📝 Actualizar producto     ║")
        print("║  4. 🗑️ Eliminar producto       ║")
        print("║  5. 🚪 Salir                   ║")
        print("╚" + "═" * 32 + "╝")

        eleccion = input("👉 Seleccione una opción: ")

        funcion = opciones.get(eleccion)
        if funcion:
            # Para la opción 4, manejamos un posible error de entrada de ID
            try:
                funcion()
            except ValueError:
                print("⚠️ Error: El ID debe ser un número entero.")
            except Exception as e:
                print(f"💥 Ocurrió un error inesperado: {e}")
        else:
            print("🚫 Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu_principal()