s = input("¿En qué color está el semáforo?: ")
if s == "verde" or s == "VERDE" or s == "Verde":
    print("Avanza")
elif s == "rojo" or s == "ROJO" or s == "Rojo":
    print("Alto")
elif s == "amarillo" or s == "AMARILLO" or s == "Amarillo":
    print("Precaución, ve frenando")
else:
    print("Color no válido")