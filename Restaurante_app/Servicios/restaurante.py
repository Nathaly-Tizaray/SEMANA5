

class Restaurante:
    def __init__(self):
        # estructura de datos
     self.clientes =[]
     self.productos= []

    # Método para agregar cliente
    def agregar_cliente(self, cliente) -> None:
        self.clientes.append(cliente)

    # Método para agregar producto
    def agregar_producto(self, producto) -> None:
        self.productos.append(producto)

    # Método para mostrar todos los clientes
    def mostrar_clientes(self) -> None:
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())