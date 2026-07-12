# Actividad 9 buscar un alumno
#buscar informacion dentro de una lista
#crear una lista conlos siguientos nombres de alumnos: ["Juan", "Maria", "Pedro", "lucia", "carlos"]
#solicitar un nombre al usuario
#si el alumno existe en la lista mostrar "alumno encontrado" y mostrar el nombre del alumno
#en caso contrario mostrar "alumno no se encuentra registrado"
#-------------------------------------------------------

lista_alumnos = ["Juan", "Maria", "Pedro", "Lucia", "Carlos"]

while True:
    nombre_alumno = input("Ingrese el nombre del alumno a buscar (o escriba 'fin' para terminar): ")
    
    if nombre_alumno == "fin":
        print("Programa terminado.")
        break

    if nombre_alumno in lista_alumnos:
        print(f"Alumno encontrado: {nombre_alumno}")
    else:
        print("Alumno no se encuentra registrado")