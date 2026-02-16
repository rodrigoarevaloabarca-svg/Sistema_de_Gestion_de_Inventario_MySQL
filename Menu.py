from Modulos.BaseDatos import listar_productos, registrar_producto, eliminar_producto, menu_actualizar_producto
from Modulos.Producto import Producto


def listar():
    print("\n" + "═" * 30)
    print("📋  LISTADO DE INVENTARIO")
    print("═" * 30)
    productos = listar_productos()
    if not productos:
        print("📭 No hay productos registrados.")
    for p in productos:
        print(p)


def registrar():
    print("\n" + "✨ REGISTRAR NUEVO PRODUCTO")
    try:
        nombre = input("📛 Nombre: ")
        cat = input("🗂️ Categoría: ")
        marca = input("🏢 Marca: ")
        precio = float(input("💰 Precio: "))
        stock = int(input("🔢 Stock: "))
        desc = float(input("📉 Descuento: "))
        peso = float(input("⚖️ Peso: "))

        nuevo = Producto(nombre=nombre, categoria=cat, marca=marca, descuento=desc, peso=peso, precio=precio,
                         stock=stock)
        registrar_producto(nuevo)
    except ValueError:
        print("❌ Error: Por favor, ingrese valores numéricos válidos para precio, stock, descuento o peso.")


def salir():
    print("\n👋 Saliendo del sistema... ¡Que tenga un gran día!")
    exit()


def menu_principal():
    # Diccionario de funciones con iconos para el flujo
    opciones = {
        '1': listar,
        '2': registrar,
        '3': menu_actualizar_producto,
        '4': lambda: eliminar_producto(int(input("🗑️ Ingrese el ID del producto a eliminar: "))),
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