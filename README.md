📦 Sistema de Gestión de Inventario (Python + MySQL)
Una aplicación de consola robusta para el control de inventarios, diseñada bajo una arquitectura modular. Permite realizar operaciones CRUD (Crear, Leer, Actualizar, Eliminar) completas, gestionando la persistencia en una base de datos relacional.

🚀 Características
Persistencia de Datos: Conexión eficiente mediante mysql-connector.

Arquitectura Modular: Separación clara entre modelos (Producto), controladores (Datos) y capa de persistencia (BaseDatos).

Interfaz de Usuario: Menú interactivo en consola con validación de tipos de datos.

Gestión de Stock: Control detallado de precios, descuentos, peso y registro automático de fechas.

🛠️ Requisitos Previos
Python 3.x

MySQL Server

Librería de conexión:

Bash
pip install mysql-connector-python
🏗️ Configuración de la Base de Datos
El proyecto incluye un script SQL de inicialización. Para configurar tu entorno:

Dirígete a la carpeta assets/.

Ejecuta el script SQL (por ejemplo, script_creacion.sql) en tu cliente MySQL (Workbench, terminal o phpMyAdmin).

El script creará automáticamente la base de datos Ejercicio_BD y la tabla Productos con la estructura necesaria.

📂 Estructura del Proyecto
Plaintext
📂 Proyecto_Inventario
├── 📄 main.py                # Punto de entrada (Menú Principal)
├── 📂 Modulos                # Lógica del sistema
│   ├── 📄 Producto.py        # Clase Modelo
│   ├── 📄 BaseDatos.py       # Consultas SQL y conexión
│   └── 📄 Datos.py           # Funciones de interfaz y lógica de negocio
└── 📂 assets                 # Recursos estáticos
    └── 📄 Script             # Script de creación de BD y tablas
⚙️ Configuración de Acceso
Modifica las credenciales en Modulos/BaseDatos.py para que coincidan con tu servidor local:

Python
def conectar_bd():
    return mysql.connector.connect(
        host="localhost",
        user="tu_usuario",
        password="tu_password",
        database="Ejercicio_BD"
    )
🖥️ Ejecución
Para iniciar el sistema, ejecuta el comando desde el directorio raíz:

Bash
python main.py
Funciones Principales:
📋 Listado: Visualización formateada con alineación de columnas.

✨ Registro: Validación de entradas numéricas para evitar cierres inesperados.

📝 Actualización: Modificación selectiva de campos por ID.

🗑️ Eliminación: Confirmación de borrado mediante el identificador único.