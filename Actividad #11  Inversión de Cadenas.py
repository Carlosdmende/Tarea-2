palabra = input("Ingrese una palabra: ")
invertida = ""
indice = len(palabra) - 1
while indice >= 0:
    invertida += palabra[indice]
    indice -= 1
print("Palabra invertida:", invertida)
