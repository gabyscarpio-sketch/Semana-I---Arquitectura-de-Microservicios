#Dataset de sensores
# Datos originales (inmutables)
celsius_datos = [20.5, 30.0, 15.2, 0.0, 40.8]

# 1. Creamos la lista vacía
fahrenheit = []

# 2. Ciclo para recorrer y convertir
for c in celsius_datos:
    f = (c * 9/5) + 32
    fahrenheit.append(f)

print("Escala Fahrenheit (Básico):", fahrenheit)
