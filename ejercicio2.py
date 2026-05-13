saldo = 1000
historial = []

PIN = "1234"
intentos = 3

while intentos > 0:
    clave = input("Ingrese su PIN: ")

    if clave == PIN:
        print("Acceso concedido.\n")
        break
    else:
        intentos -= 1
        print(f"PIN incorrecto. Intentos restantes: {intentos}")

if intentos == 0:
    print("Cuenta bloqueada.")
else:

    while True:
        print("MENÚ DEL CAJERO")
        print("1. Consultar saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Ver historial")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        
        if opcion not in ["1", "2", "3", "4", "5"]:
            print("Opción no válida.")
            continue

      
        if opcion == "1":
            print(f"Su saldo actual es: ${saldo:.2f}")

   
        elif opcion == "2":

            deposito = float(input("Ingrese el monto a depositar: "))

            if deposito <= 0:
                print("El monto debe ser mayor a 0.")
            else:
                saldo += deposito
                historial += [f"Depósito: +${deposito:.2f}"]
                print("Depósito realizado con éxito.")

  
        elif opcion == "3":

            retiro = float(input("Ingrese el monto a retirar: "))

            if retiro <= 0:
                print("El monto debe ser mayor a 0.")

            elif retiro > saldo:
                print("Fondos insuficientes.")

            else:
                saldo -= retiro
                historial += [f"Retiro: -${retiro:.2f}"]
                print("Retiro realizado con éxito.")

       
        elif opcion == "4":
            print("HISTORIAL DE TRANSACCIONES")

            if len(historial) == 0:
                print("No hay transacciones registradas.")
            else:
                for movimiento in historial:
                    print(movimiento)

     
        elif opcion == "5":
            print("Gracias por usar el cajero automático.")
            break