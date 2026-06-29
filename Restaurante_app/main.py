
from Modelos.producto import Producto
from Modelos.cliente import Cliente
from Servicios.restaurante import Restaurante


def main():
    # CREACIÓN DE OBJETOS CLIENTE
    cliente1 = Cliente("0102030405", "Carlos Gómez", "0999999999", 0.0, False, 1)
    cliente2 = Cliente("0908070605", "Ana Martínez", "0988888888", 15.50, True, 12)
    
    # CREACIÓN DE OBJETOS PRODUCTO
    producto1 = Producto("Hamburguesa Especial", 8.50)
    producto2 = Producto("Papas Fritas", 3.00)

    # CREACIÓN DEL OBJETO RESTAURANTE
    mi_restaurante = Restaurante()

    # Agregar clientes y productos
    mi_restaurante.agregar_cliente(cliente1)
    mi_restaurante.agregar_cliente(cliente2)
    mi_restaurante.agregar_producto(producto1)
    mi_restaurante.agregar_producto(producto2)

    # SALIDA EN CONSOLA
    print("=== CLIENTES REGISTRADOS === ")
    mi_restaurante.mostrar_clientes()   

    print("=== PRODUCTOS REGISTRADOS === ")
    mi_restaurante.mostrar_productos()   
    
    print("\n--- LISTA DE CLIENTES REGISTRADOS ---")
    mi_restaurante.mostrar_clientes()

if __name__ == "__main__":
    main()