print("Seleccione un vehiculo:\n pickup: $6.00 \n gandola $7.00 \n mudanza: $10.0") 
vehiculo = input().capitalize() 
distancia = float(input("Escriba la distancia"))
match vehiculo: 
    case "Pickup": 
        base = 6.0 
    case "Gandola": 
        base = 7.0 
    case "Mudanza": 
        base = 10.0 
    case _: 
        base = 0.0
        print("Error") 
 
if base > 0: 
    total = base + (distancia * 1.5) 
    print(f"El costo total es: ${total}") 
            

