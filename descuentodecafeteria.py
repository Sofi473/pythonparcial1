total = float(input("Ingresa el total de compra: "))
if total >= 100:
    descuento = total * 0.10
    print("Tu descuento es:", descuento)
    print("Total a pagar:", total - descuento)
else:
    print("No hay descuento")
    print("Total a pagar:", total)