PIN_CORRECTO = "1234"
saldo = 1000
intentos = 0
max_intentos = 3

while intentos < max_intentos:
    pin = input("Ingrese su clave: ")
    if pin == PIN_CORRECTO:
        print("clave correcta. wuelcom.")
        break
        print("")
    else:
        intentos += 1
        if intentos < max_intentos:
            print("PIN incorrecto. dale otra vez.")
        else:
            print("Cuenta bloqueada intento muchas veces (unete a movistar 🗣️🗣️🗣️).")

if intentos == max_intentos:
    pass
else:
    opcion = ""
    while opcion != "4":
        print("")
        print("Menú de opciones:")
        print("1. Consultar saldo")
        print("2. Depositar")
        print("3. Retirar")
        print("4. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print(f"Su saldo es: ${saldo}")
        elif opcion == "2":
            monto = input("Ingrese el monto a depositar: ")
            if monto.isdigit() and int(monto) > 0:
                monto = int(monto)
                saldo += monto
                print(f"Depósito realizado. Saldo actual: ${saldo}")
            else:
                print("Monto inválido. Debe ser un número positivo.")
        elif opcion == "3":
            monto = input("Ingrese el monto a retirar: ")
            if monto.isdigit():
                monto = int(monto)
                if monto > 0 and monto % 10 == 0 and monto <= saldo:
                    restante = monto
                    billetes_100 = restante // 100
                    restante = restante % 100
                    billetes_50 = restante // 50
                    restante = restante % 50
                    billetes_20 = restante // 20
                    restante = restante % 20
                    billetes_10 = restante // 10

                    saldo -= monto
                    print(f"Retiro exitoso. Saldo actual: ${saldo}")
                    print("money en la mano savroso:")
                    print(f"100: {billetes_100}")
                    print(f"50: {billetes_50}")
                    print(f"20: {billetes_20}")
                    print(f"10: {billetes_10}")
                else:
                    if monto <= 0:
                        print("El monto debe ser mayor que cero por dios.")
                    elif monto % 10 != 0:
                        print("El monto debe ser múltiplo de 10 aprende.")
                    elif monto > saldo:
                        print("Saldo insuficiente para realizar el retiro. pobre nojoda.")
            else:
                print("Monto inválido. Debe ser un número entero lease 100 anos de seriedad.")
        elif opcion == "4":
            print("Gracias por usar el cajero automático. nos vemos.")
        else:
            print("Opción no válida. dale otra vez.")