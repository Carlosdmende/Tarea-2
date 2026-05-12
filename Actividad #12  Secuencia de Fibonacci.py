n = int(input("Ingrese la cantidad de términos de Fibonacci: "))
a, b = 0, 1

for i in range(n):
    print(a, end=" " if i < n - 1 else "")
    a, b = b, a + b

print()