class Producto:
    def __init__(self, productoid=None, nombre=None, categoria=None, marca=None,
                 precio=None, stock=None, descuento=None, peso=None, fecha_ingreso=None):
        self.__id = productoid
        self.__nombre = nombre
        self.__categoria = categoria
        self.__marca = marca
        self.__precio = precio
        self.__stock = stock
        self.__descuento = descuento
        self.__peso = peso
        self.__fecha_ingreso = fecha_ingreso

    # Getters y Setters
    def get_id(self): return self.__id
    def set_id(self, id): self.__id = id

    def get_nombre(self): return self.__nombre
    def set_nombre(self, nombre): self.__nombre = nombre

    def get_categoria(self): return self.__categoria
    def set_categoria(self, categoria): self.__categoria = categoria

    def get_marca(self): return self.__marca
    def set_marca(self, marca): self.__marca = marca

    def get_precio(self): return self.__precio
    def set_precio(self, precio): self.__precio = precio

    def get_stock(self): return self.__stock
    def set_stock(self, stock): self.__stock = stock

    def get_descuento(self): return self.__descuento
    def set_descuento(self, descuento): self.__descuento = descuento

    def get_peso(self): return self.__peso
    def set_peso(self, peso): self.__peso = peso

    def get_fecha_ingreso(self): return self.__fecha_ingreso
    def set_fecha_ingreso(self, fecha): self.__fecha_ingreso = fecha

    def __str__(self):
        # Definimos anchos fijos para asegurar alineación vertical perfecta
        return (
            f"🆔 {str(self.__id).ljust(4)} | "
            f"📦 {self.__nombre.ljust(34)} | "
            f"🏢 {self.__marca.ljust(17)} | "
            f"📂 {self.__categoria.ljust(15)} | "
            f"💰 {str(f'${self.__precio:,.2f}').rjust(10)} | "
            f"🔢 {str(self.__stock).rjust(5)} ud. | "
            f"📉 {str(self.__descuento).rjust(5)}% | "
            f"⚖️ {str(self.__peso).rjust(5)}g | "
            f"📅 {self.__fecha_ingreso}"
        )