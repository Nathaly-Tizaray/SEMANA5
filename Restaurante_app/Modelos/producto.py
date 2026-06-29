class Producto:
 def __init__(self,
    cedula: str,
    nombre: str,
    telefono: str,
    precio: float,
    frecuente: bool,
    visitas: int
    ):
        
     # Identificadores descriptivos para almacenar
        # la información de cada producto
        self.nombre = nombre

        # Tipos de datos numéricos
        self.precio = precio
        self.visitas = visitas

        # Tipo de dato lógico
        self.frecuente = frecuente


def mostrar_informacion(self) -> str:
        # Retorna una cadena de texto con la
        # información principal del producto
        return (
            f"Nombre: {self.nombre} | "
            f"Precio: {self.precio} | "
            f"Visitas: {self.visitas} | "
            f"Frecuente: {self.frecuente}"
        )


def _str_(self) -> str:
        # Representación en texto del objeto Producto
        return (
            f"{self.nombre} | "
            f"{self.precio} | "
            f"{self.visitas} | "
            f"{self.frecuente}"
        )