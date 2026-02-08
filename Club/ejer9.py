# 1. Recibimos la entrada del usuario
caracter = input("Introduce un solo carácter para analizar: ")

# 2. Validación de seguridad (por si introducen más de un carácter)
if len(caracter) != 1:
    print("Error: Por favor, ingresa solo UN carácter.")
else:
    # 3. Normalizamos y verificamos usando el operador 'in'
    # La pista sugiere: if letra.lower() in "aeiou"
    es_vocal = caracter.lower() in "aeiouáéíóú" # Incluimos tildes por si acaso

    # 4. Devolvemos el mensaje de confirmación
    if es_vocal:
        print(f"Confirmación: El carácter '{caracter}' es una vocal. (True)")
    else:
        print(f"Detección: El carácter '{caracter}' NO es una vocal. (False)")
