n = int(input("Ingrese la base del triángulo: "))
for fila in range(1, n + 1):
    for columna in range(fila):
        print("*", end="")
    print()