from Modulos.Producto import Producto
from Modulos.BaseDatos import listar_productos, registrar_producto, eliminar_producto, buscar_producto_por_id, actualizar

def listar_todo():
    print("\n" + "═" * 30)
    print("📋  LISTADO DE TODO EL INVENTARIO")
    print("═" * 30)
    productos = listar_productos()
    if not productos:
        print("📭 No hay productos registrados.")

    for p in productos:
        print(p)

def listar_por_producto():
    print("\n" + "═" * 30)
    print("📋  BUSQUEDA POR ID")
    print("═" * 30)
    id_producto = input("👉 Ingrese el ID del producto que desea: ")
    buscar_producto_por_id(id_producto)

def menu_listar():
    print("\n" + "═" * 30)
    print("📋  BUSQUEDA PRODUCTO")
    print("═" * 30)
    print("1. Listar todos los productos")
    print("2. Buscar por ID")
    print("3. Salir")
    print("═" * 30)
    opcion=input("Ingresa tu opcion :")

    match opcion:
        case "1": listar_todo()
        case "2": listar_por_producto()
        case "3": return
        case _: print("Opcion no valida")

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

def menu_actualizar_producto():
    print("\n--- 📝 MODIFICAR PRODUCTO ---")
    id_producto = input("👉 Ingrese el ID del producto que desea modificar: ")

    producto_actual = buscar_producto_por_id(id_producto)
    if not producto_actual:
        return

    opciones = {
        "1": ("Nombre", "📛 Nombre"),
        "2": ("Categoria", "🗂️ Categoría"),
        "3": ("Marca", "🏢 Marca"),
        "4": ("Precio", "💵 Precio"),
        "5": ("Stock", "🔢 Stock"),
        "6": ("descuento", "📉 Descuento"),
        "7": ("peso", "⚖️ Peso"),
        "8": ("Salir", "🔙 Volver al menú")
    }


    print("\n❓ ¿Qué desea modificar?")
    for clave, valor in opciones.items():
        print(f"   {clave}. {valor[1]}")

    seleccion = input("\nSeleccione una opción (1-8): ")
    if seleccion == "8":
        print("Regresando...")
        return

    if seleccion in opciones:
        columna_bd, nombre_legible = opciones[seleccion]
        nuevo_valor = input(f"🆕 Ingrese el nuevo valor para {nombre_legible}: ")

        exito = actualizar(id_producto, columna_bd, nuevo_valor)

        if exito:
            print(f"✨ {nombre_legible} actualizado con éxito.")
        else:
            print("❌ Hubo un error al actualizar.")
    else:
        print("🚫 Opción no válida.")

def eliminar():
    print("\n" + "🗑️ ELIMINAR PRODUCTO")

    productoid = int(input("🗑️ Ingrese el ID del producto a eliminar: "))
    confirmar = input(F"Estas Seguro q quieres eliminar el producto con ID {productoid}? (S/N):").lower()

    if confirmar == "s":
        eliminar_producto(productoid)
    else:
        print("Eliminacion cancelada por el usuario.")

def salir():
    print("\n👋 Saliendo del sistema... ¡Que tenga un gran día!")
    exit()