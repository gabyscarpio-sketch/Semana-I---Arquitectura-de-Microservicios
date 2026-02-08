 # Transaccion validada
metodo = input("Seleccione un metodo de pago (tarjeta o pagomovil): ").lower()

if metodo == "pagomovil":
    entrada = input("Ingrese su clave (máx 8 dígitos): ")
    
    if entrada.isdigit():
        clave = entrada[:8] # Aquí limitamos a 8 caracteres
        print(f"Clave de pagomovil procesada: {clave}")
    elif entrada > [8]:
        print("Entrada no valida: solo se permiten números.")

elif metodo == "tarjeta":
    entrada = input("Ingrese su clave (máx 16 dígitos): ")
    
    if entrada.isdigit():
        clave = entrada[:16] # Aquí limitamos a 16 caracteres
        print(f"Clave de tarjeta procesada: {clave}")
    else:
        print("Entrada no valida: solo se permiten números.")
else:
    print("Método de pago no reconocido.")                  
