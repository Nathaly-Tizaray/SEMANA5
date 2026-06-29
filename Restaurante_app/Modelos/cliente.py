class Cliente:
    
   def __init__(self,
    cedula: str,
    nombre: str,
    telefono: str,
    precio: float,
    frecuente: bool,
    visitas: int
    ):
      
    # Identificadores descriptivos para información
    self. cedula = cedula
    self. nombre= nombre 
    self. telefono= telefono 

    # identicadores numéricos
    self. precio= precio
    self.visitas= visitas 

    #  datos boleanos
    self. frecuente = frecuente 

def mostrar_informacion(self) -> str:
    # información prinncipal del cliente
    return(
       f"Cédula: {self.cedula} | "
        f"Nombre: {self.nombre} | "
        f"Teléfono: {self.telefono} | "
        f"Precio: {self.precio} | "
        f"Visitas: {self.visitas} | "
        f"Frecuente: {self.frecuente}"
       
    )

