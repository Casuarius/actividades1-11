#crear un programa que simule el ingreso a un cajero automatico mediante su PIN
# Consignas
# el PIN correcto sera 4321
# el usuario tendra 3 intentos para ingresar el PIN correcto
# el PIN sera guardado como una variable tipo INT
# el valor ingresado por el ususario sera guardado como una variable tipo INT
# 1 si el PIN es correcto, se mostrara un mensaje de bienvenida
# 2 si el PIN es incorrecto, se mostrara un mensaje de error y se le restara un intento
# 3 si el usuario agota los 3 intentos, se mostrara un mensaje de bloqueo y se terminara el programa
#------------------------------------------------------------------------------------------------------
correct_password = 4321
attempts = 0
max_attempts = 3
password = int(input("Ingrese su PIN: "))

while attempts < max_attempts:
    if password == correct_password:
        print("ACCESO CONCEDIDO")
        break
    else:
        attempts += 1
        if attempts < max_attempts:
            print(f"PIN incorrecto. Le quedan {max_attempts - attempts} intentos.")
            password = int(input("Ingrese su PIN nuevamente: "))
        else:
            print("ha realizado muchos intentos. Su tarjeta ha sido bloqueada.")