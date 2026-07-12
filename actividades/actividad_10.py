#buscar productos dentro de un inventario
#crear una lista con distintos productos: ["manzanas", "bananas", "naranjas", "peras", "uvas"]
#solicitar un producto al usuario
#si existe debera mostrar "producto disponible" de lo contrario debera mostrar "producto no disponible"
#terminar el programa cuando el usuario ingrese "fin"
#-------------------------------------------------------

lista_productos = ["manzanas", "bananas", "naranjas", "peras", "uvas"]

while True:
    producto = input("Ingrese el nombre del producto a buscar (o escriba 'fin' para terminar): ")
    
    if producto == "fin":
        print("Programa terminado.")
        break

    if producto in lista_productos:
        print(f"Producto disponible: {producto}")
    else:
        print("Producto no disponible")