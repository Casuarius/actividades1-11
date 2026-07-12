#practica 7, lista de compras
#crear una lista donde el usuario pueda agregar productos a su lista de compras
#el usuario podra agregar productos hasta que decida salir del programa
#el programa debera solicitar al usuario que ingrese el nombre del producto para una lista de compras
#el programa seguira solicitando productos hasta que el usuario ingrese "fin" para finalizar la lista
#al finalizar, el programa debera mostrar la lista completa de productos ingresados por el usuario y la cantidad total de productos en la lista
#------------------------------------------------------

ingreso = True
lista_compras = []
while ingreso == True:
    producto = input("Ingrese el nombre del producto (o 'fin' para finalizar): ")
    if producto.lower() == "fin":
        ingreso = False
    else:
        lista_compras.append(producto)
        print(f"Producto '{producto}' agregado a la lista.")

print("\nLista de compras:")
for i, producto in enumerate(lista_compras, start=1):
    print(f"{i}. {producto}")

print(f"\nCantidad total de productos: {len(lista_compras)}")