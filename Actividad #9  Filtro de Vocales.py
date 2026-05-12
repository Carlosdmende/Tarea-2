frase = input("Escribe una frase: ")
vocales = "aeiouAEIOU"
contador = 0
for calactel in frase:
    if calactel in vocales:
        contador += 1
print("La frase tiene", contador, "vocales.")
