#guardar informacion utilizando un diccionario
#crear un programa que que permita registrar alumnos
#la clave sera el dni
#el valor sera el nombre del alumno
#el programa debera permitir ingresar alumnos hasta que el usuario ingrese "fin"
#luego debera solicitar un dni al usuario y mostrar el nombre del alumno correspondiente
#si el dni no existe debera mostrar "alumno no registrado"
#-------------------------------------------------------
alumnos = {}

while True:
    dni = input("Ingrese el DNI del alumno (o escriba 'fin' para terminar): ")
    
    if dni == "fin":
        print("Programa terminado.")
        break

    nombre = input("Ingrese el nombre del alumno: ")
    alumnos[dni] = nombre

while True:
    dni_buscar = input("Ingrese el DNI del alumno a buscar (o escriba 'fin' para terminar): ")
    
    if dni_buscar == "fin":
        print("Programa terminado.")
        break

    if dni_buscar in alumnos:
        print(f"Alumno encontrado: {alumnos[dni_buscar]}")
    else:
        print("Alumno no registrado")