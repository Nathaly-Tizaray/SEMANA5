# Restaurante App 

Una aplicación de consola desarrollada en Python que implementa los principios de la Programación Orientada a Objetos (POO) para gestionar de forma eficiente el flujo de información de un restaurante, permitiendo la administración estructurada de clientes y productos.

---

## Estructura del Proyecto

El proyecto sigue una arquitectura modular, separando las entidades de datos (modelos) de la lógica de negocio (servicios) dentro del directorio principal:

restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py

##nFuncionalidades

 Crear objetos de tipo Cliente.
 Crear objetos de tipo Producto.
 Registrar clientes en el restaurante.
 Registrar productos en el menú del restaurante.
 Mostrar la información almacenada.
 Organizar el programa mediante módulos y clases.
 
##Conceptos Aplicados
###Identificadores Descriptivos

Se utilizan nombres claros y significativos para clases, métodos, atributos y variables, facilitando la lectura y comprensión del código:

##Ejemplos:
 ⁠*Cliente⁠
 ⁠*Producto⁠
 *⁠Restaurante⁠
 *⁠cedula⁠
 *⁠precio⁠
 *⁠visitas⁠
 *⁠frecuente⁠
 *⁠agregar_cliente()⁠
 *⁠mostrar_informacion()⁠

##Tipos de Datos
Durante el desarrollo del programa se utilizan diferentes tipos de datos:

Tipo	  Ejemplo
str	      cedula, nombre, telefono
int	      visitas
float	  precio
bool	  fecuente

""Anotaciones de Tipos
Se emplean anotaciones de tipos para indicar el tipo de dato esperado en parámetros y valores de retorno.
cedula: str
precio: float
visitas: int

def mostrar_informacion(self) -> str

""Estructuras de Datos Compuestas
La clase ⁠Restaurante⁠ utiliza listas para almacenar múltiples objetos
self.clientes = []
self.productos = []
Estas estructuras permiten registrar varios clientes y productos dentro del sistema.
Programación Orientada a Objetos

El proyecto aplica conceptos fundamentales de POO:
 *Clases
 *Objetos
 *Atributos
 *Métodos
 *Modularidad
 
Buenas Prácticas Aplicadas

 *Uso de identificadores descriptivos.
 *Organización del código en módulos.
 *Separación de responsabilidades mediante clases.
 *Uso de anotaciones de tipos.
 *Comentarios claros para facilitar el aprendizaje.
 *Función principal ⁠main()⁠ como punto de entrada del programa.