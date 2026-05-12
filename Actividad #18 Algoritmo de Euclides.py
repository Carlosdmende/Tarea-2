def mcd(a, b):
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a

x = int(input('Ingrese el primer número: '))
y = int(input('Ingrese el segundo número: '))
print('El maximo comun divisor es:', mcd(x, y))
