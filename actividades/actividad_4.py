#control de accesom- practica 4
#determinar si una persna puede ingresar a un lugar determinado, para ello se debe de cumplir con los siguientes requisitos:
#1. ser mayor de edad
#2. tener una invitacion
#una persona podra ingresar solamente si:
# es mayor o igual a 18 años y tiene una invitacion
# si puede ingresar debera mostrarse  : ACCESO PERMITIDO
# si no puede ingresar debera mostrarse: ACCESO DENEGADO
#al finalizar debe preguntar si desea verificar otra persona, si la respuesta es afirmativa
#  se debera repetir el proceso
#  de lo contrario se debera mostrar un mensaje de despedida y finalizar el programa
#--------------------------------------------------------------------------------------------

age_aproved = 18
invitation = False
while True:
    age = int(input("ingresar edad de invitado: "))
    invitation = input("tiene invitacion? (si/no): ").lower() == "si"
    if age >= age_aproved and invitation:
        print("ACCESO PERMITIDO")
    else:
        print("ACCESO DENEGADO")
    continue_verification = input("desea verificar otra persona? (si/no): ").lower() == "si"
    if not continue_verification:
        print("que tenga un buen dia. PROGRAMA FINALIZADO")
        break