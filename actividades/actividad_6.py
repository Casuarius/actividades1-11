# comenzar el programa solicitando un PIN  del cajero automatico
# el PIN correcto es 4321
# el usuario tendra 3 intentos para ingresar el PIN correcto
#   si el PIN es correcto, se mostrara el siguiente menu
# 1. consultar saldo
# 2. depositar dinero
# 3. salir
# para este ejercicio, la opcion de consultar saldo debe mostrar un saldo fijo de $50.000.
# la opcion de depositar dinero solo debera mosrtar un mensaje indicando que el dinero ha sido depositado correctamente.
# la operacion de salir debe terminar el programa
# -----------------------------------------------------

correct_pin = "4321"
attempts = 0
max_attempts = 3
while attempts < max_attempts:
    pin = input("Ingrese su PIN: ")
    if pin == correct_pin:
        print("PIN correcto. Accediendo al menú...")
        while True:
            print("\nMenú:")
            print("1. Consultar saldo")
            print("2. Depositar dinero")
            print("3. Salir")
            option = input("Seleccione una opción: ")
            if option == "1":
                print("Su saldo es: $50,000")
            elif option == "2":
                print("Dinero depositado correctamente.")
            elif option == "3":
                print("Saliendo del programa...")
                break
            else:
                print("Opción no válida. Intente nuevamente.")
        break
    else:
        attempts += 1
        print(f"PIN incorrecto. Intentos restantes: {max_attempts - attempts}")
        if attempts == max_attempts:
            print("Ha excedido el número máximo de intentos. ingreso denegado.")