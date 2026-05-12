n = int(input("Ingrese el valor de N: "))

print(f"Números primos de 1 a {n}:")
for num in range(2, n + 1):
    esprimo = True
    for divisor in range(2, num):
        if num % divisor == 0:
            esprimo = False
            break
    if esprimo:
        print(num)