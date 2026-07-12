#practica 8
#registrar invitados para un evento, crear un programa que permita ingresar nombres de invitados, cuando el usuario ingrese "fin" el programa debera mostrar la lista completa de invitados y la cantidad total de invitados registrados
# al finalizar ordenar la lista alfabeticamente, mostrar los invitados y mostrar la cantidad total de invitados
#------------------------------------------------------

lista_invitados = []

while True:
    nombre = input("Ingrese el nombre del invitado (o 'fin' para terminar): ")
    if nombre == "fin":
        break
    lista_invitados.append(nombre)

print(f"\nCantidad total de invitados: {len(lista_invitados)}")

lista_invitados.sort()
print("\nLista de invitados:")
for invitado in lista_invitados:
    print(invitado)