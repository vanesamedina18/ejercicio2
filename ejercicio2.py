saldo = 1000
historial = []

while True:
    print("MENÚ DEL CAJERO")
    print("1. Consultar saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Ver historial")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        print(f"Su saldo actual es: ${saldo}")

    elif opcion == "2":
        deposito = float(input("Ingrese el monto a depositar: "))

        if deposito > 0:
            saldo += deposito
            historial += [f"Depósito: +${deposito}"]
            print("Depósito realizado con éxito.")
        else:
            print("El monto debe ser mayor a 0.")

    elif opcion == "3":
        retiro = float(input("Ingrese el monto a retirar: "))

        if retiro > saldo:
            print("Fondos insuficientes.")
        elif retiro > 0:
            saldo -= retiro
            historial += [f"Retiro: -${retiro}"]
            print("Retiro realizado con éxito.")
        else:
            print("El monto debe ser mayor a 0.")

    elif opcion == "4":
        print(" HISTORIAL DE TRANSACCIONES ")

        if len(historial) == 0:
            print("No hay transacciones registradas.")
        else:
            for movimiento in historial:
                print(movimiento)

    elif opcion == "5":
        print("Gracias por usar el cajero automático.")
        break

    else:
        print("Opción no válida.")