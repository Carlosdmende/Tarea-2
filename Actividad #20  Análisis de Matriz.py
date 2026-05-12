matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

suma = 0
for fila in matriz:
    for elemento in fila:
        suma += elemento

print("Suma de la matriz:", suma)
