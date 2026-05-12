numero = int(input("Ingresa un número entero no negativo: "))

if numero < 0:
    print("El factorial no está definido para números negativos.")
else:
    factorial = 1
    for i in range(2, numero + 1):
        factorial *= i
    print(f"El factorial de {numero} es {factorial}")
