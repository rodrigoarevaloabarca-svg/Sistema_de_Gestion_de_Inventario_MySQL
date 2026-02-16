Este es un proyecto de Sistema de Gestión de Inventario desarrollado en Python con integración a una base de datos MySQL. A continuación, presento la documentación técnica estructurada para que puedas presentarla o mantener el código de forma profesional.

📦 Documentación: Sistema de Gestión de Inventario
1. Descripción General
Este sistema permite administrar un catálogo de productos almacenado en una base de datos relacional. El software sigue el patrón de diseño modular, separando la lógica de representación de datos (Clase Producto), el acceso a datos (Base de Datos) y la interacción con el usuario (Interfaz de Consola).

2. Estructura del Proyecto
El proyecto se divide en tres archivos principales:

Producto.py: Define el modelo de datos y la estructura del objeto Producto.

BaseDatos.py: Contiene toda la lógica de conexión y consultas SQL (CRUD).

Main.py: Orquestador del programa y menú interactivo.

3. Especificaciones Técnicas
A. Modelo de Datos (Producto.py)
La clase Producto utiliza encapsulamiento (atributos privados con __) para proteger la integridad de los datos.

Atributos principales:
| Atributo | Tipo | Descripción |
| :--- | :--- | :--- |
| id | Int | Identificador único (Primary Key en DB) |
| nombre | String | Nombre comercial del producto |
| precio | Float | Valor unitario |
| stock | Int | Cantidad disponible en bodega |
| fecha_ingreso | DateTime | Registro automático de creación |

B. Módulo de Persistencia (BaseDatos.py)
Utiliza la librería mysql-connector-python. Implementa las operaciones CRUD:

Create: registrar_producto()

Read: listar_productos() y buscar_producto_por_id()

Update: ejecutar_actualizacion_unica()

Delete: eliminar_producto()

C. Interfaz de Usuario (Main.py)
Un bucle while infinito que gestiona las entradas del usuario mediante un diccionario de funciones, lo que optimiza la legibilidad y evita el exceso de sentencias if-elif.

4. Requisitos del Sistema
Para ejecutar este proyecto, asegúrate de cumplir con:

Python 3.x instalado.

MySQL Server en ejecución.

Librería de conexión:

Bash
pip install mysql-connector-python
Base de Datos: Se requiere una base de datos llamada Ejercicio_BD y una tabla Productos con las columnas correspondientes (ID autoincremental, Nombre, Categoría, Marca, Precio, Stock, Descuento, Peso, FechaIngreso).

5. Diagrama de Flujo Lógico
A continuación se detalla cómo interactúan los módulos:

Inicio: El usuario ejecuta Main.py.

Selección: El usuario elige una opción (ej. Registrar).

Captura: Main.py solicita los datos y crea una instancia de la clase Producto.

Persistencia: Se envía el objeto a BaseDatos.py.

SQL: Se abre conexión, se ejecuta el INSERT y se cierra la conexión.

Feedback: El sistema confirma la operación al usuario.

6. Manejo de Errores
El sistema incluye bloques try-except para prevenir cierres inesperados en:

Fallos de conexión a la base de datos.

Entradas de texto donde se esperan números (ej. Precios o IDs).

Intentos de actualización de productos inexistentes.