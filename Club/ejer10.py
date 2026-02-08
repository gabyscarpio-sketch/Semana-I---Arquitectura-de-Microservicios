def es_numero_perfecto(numero):
    # 1. Validamos que sea un entero positivo
    if numero <= 0:
        return False
    
    # 2. Variable acumuladora que empieza en 0
    suma_divisores = 0
    
    # 3. Bucle para buscar divisores (desde 1 hasta el número anterior)
    # Usamos range(1, numero) porque el número mismo no se incluye
    for i in range(1, numero):
        # Si el resto es 0, i es un divisor
        if numero % i == 0:
            suma_divisores += i  # Lo sumamos al acumulador
            
    # 4. Comprobamos si la suma es igual al número original
    return suma_divisores == numero

# --- Prueba del script ---
num_usuario = int(input("Ingrese un número para verificar si es perfecto: "))

if es_numero_perfecto(num_usuario):
    print(f"¡Confirmado! {num_usuario} es un número perfecto.")
else:
    print(f"El número {num_usuario} no cumple la propiedad de perfección.")
