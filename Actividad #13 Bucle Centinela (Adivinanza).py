numero_secreto = 42

while True:
    entrada = input("Adivina el número secreto: ")
    if not entrada.isdigit():
        print("Ingresa un número válido.")
    else:
        numero = int(entrada)
        if numero == numero_secreto:
            print("¡Correcto! Adivinaste el número secreto.")
            break
        elif numero < numero_secreto:
            print("Demasiado bajo. Intenta otra vez.")
        else:
            print("Demasiado alto. Intenta otra vez.")
