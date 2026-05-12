numero = None
while numero is None or numero <= 0:
    entrada = input("Ingresa un número positivo: ")
    entrada = entrada.strip()
    AO = False
    AE = False
    valido = True

    for caracter in entrada:
        if caracter == '.':
            if AO:
                valido = False
                break
            AO = True
        elif '0' <= caracter <= '9':
            AE = True
        else:
            valido = False
            break

    if valido and AE and entrada != '.':
        numero = float(entrada)
        if numero <= 0:
            print("El número debe ser mayor que cero. Intenta de nuevo.")
            numero = None
    else:
        print("Entrada inválida. Ingresa un número válido.")
        numero = None
print(f"Número válido ingresado: {numero}")