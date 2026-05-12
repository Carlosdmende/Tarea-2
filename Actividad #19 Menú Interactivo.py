while True:
    print("\nMenú interactivo")
    print("1. Sumar dos números")
    print("2. Restar dos números")
    print("3. Multiplicar dos números")
    print("4. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        a = float(input("Ingresa el primer número: "))
        b = float(input("Ingresa el segundo número: "))
        print(f"Resultado: {a} + {b} = {a + b}")
    elif opcion == "2":
        a = float(input("Ingresa el primer número: "))
        b = float(input("Ingresa el segundo número: "))
        print(f"Resultado: {a} - {b} = {a - b}")
    elif opcion == "3":
        a = float(input("Ingresa el primer número: "))
        b = float(input("Ingresa el segundo número: "))
        print(f"Resultado: {a} * {b} = {a * b}")
    elif opcion == "4":
        print("Saliendo...")
        break
    else:
        print("Opción no válida. Intenta de nuevo.")
