import mysql.connector
from Modulos.Producto import Producto
from datetime import datetime

def conectar_bd():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin123",
            database="Ejercicio_BD"
        )
        return conexion
    except mysql.connector.Error as err:
        print(f"❌ Error de conexión: {err}")
        return None



def registrar_producto(producto):
    conexion = conectar_bd()
    if conexion:
        try:
            cursor = conexion.cursor()
            sql = "INSERT INTO Productos (Nombre, Categoria, Marca, Precio, Stock, descuento, peso, fechaingreso) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
            fecha_ingreso = datetime.now()
            valores = (producto.get_nombre(), producto.get_categoria(), producto.get_marca(), producto.get_precio(), producto.get_stock(), producto.get_descuento(), producto.get_peso(), fecha_ingreso)
            cursor.execute(sql, valores)
            conexion.commit()
            print("✅ ¡Producto guardado exitosamente!")
        except Exception as e:
            conexion.rollback()
            print(f"⚠️ Error al guardar: {e}")
        finally:
            cursor.close()
            conexion.close()


def listar_productos():
    conexion = conectar_bd()
    lista = []

    print("\n--- 📋 LISTA DE PRODUCTOS EN INVENTARIO ---")
    encabezado = (
        f"🆔 {'ID'.ljust(4)} | "
        f"📦 {'NOMBRE DEL PRODUCTO'.ljust(34)} | "
        f"🏢 {'MARCA'.ljust(17)} | "
        f"📂 {'CATEGORIA'.ljust(17)} | "
        f"💰 {'PRECIO'.rjust(10)} | "
        f"🔢 {'STOCK'.rjust(5)} ud. | "
        f"📉 {'DESC.'.rjust(5)}% | "
        f"⚖️ {'PESO'.rjust(5)}g | "
        f"📅 {'FECHA INGRESO'}"
    )
    subrayado = "-" * len(encabezado)
    print(encabezado)
    print(subrayado)

    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM Productos")
            for row in cursor.fetchall():
                p = Producto(
                    productoid=row[0], nombre=row[1], categoria=row[2],
                    marca=row[3], precio=row[4], stock=row[5],
                    descuento=row[6], peso=row[7], fecha_ingreso=row[8]
                )
                lista.append(p)
        except Exception as e:
            print("")
        finally:
            cursor.close()
            conexion.close()

    print(subrayado)
    return lista

def buscar_producto_por_id(id_prod):
    conexion = conectar_bd()
    if not conexion:
        return None

    try:
        cursor = conexion.cursor()
        sql = "SELECT Nombre, Categoria, Marca, Precio, Stock FROM Productos WHERE Productoid = %s"
        cursor.execute(sql, (id_prod,))
        resultado = cursor.fetchone()

        if resultado:
            print(f"\n🔍 Producto encontrado:")
            print(f"   🆔 ID: {id_prod}")
            print(f"   🏷️ Nombre: {resultado[0]} ({resultado[2]})")
            print(f"   💰 Precio: ${resultado[3]} | 📉 Stock: {resultado[4]}")
            return resultado
        else:
            print(f"🚫 No existe un producto con el ID: {id_prod}")
            return None
    except Exception as e:
        print(f"💥 Error en la búsqueda: {e}")
        return None
    finally:
        if conexion.is_connected():
            cursor.close()
            conexion.close()


def actualizar(id_prod, columna, valor):
    conexion = conectar_bd()
    if conexion:
        try:
            cursor = conexion.cursor()
            sql = f"UPDATE Productos SET {columna} = %s WHERE Productoid = %s"
            cursor.execute(sql, (valor, id_prod))
            conexion.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"⚙️ Error técnico: {e}")
            return False
        finally:
            cursor.close()
            conexion.close()
    return False

def eliminar_producto(id_producto):
    conexion = conectar_bd()
    if conexion:
        try:
            cursor = conexion.cursor()
            sql = "DELETE FROM Productos WHERE Productoid = %s"
            cursor.execute(sql, (id_producto,))
            conexion.commit()
            if cursor.rowcount > 0:
                print(f"🗑️ Producto con ID {id_producto} eliminado correctamente.")
            else:
                print(f"⚠️ No se encontró el ID {id_producto} para eliminar.")
        except Exception as e:
            conexion.rollback()
            print(f"❌ Error al eliminar: {e}")
        finally:
            cursor.close()
            conexion.close()