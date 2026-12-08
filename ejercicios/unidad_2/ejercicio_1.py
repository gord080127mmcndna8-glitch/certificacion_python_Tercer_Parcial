def calcular(p1, p2, p3):
    calcular = p1 + p2 + p3
    return calcular

def calcular_iva(calcular):
    calcular_iva = calcular * 0.16
    return calcular_iva

def venta_total(calcular, calcular_iva):
    venta_total = calcular + calcular_iva
    return venta_total

subtotal = calcular(50, 20, 50)
iva = calcular_iva(subtotal)
total = venta_total(subtotal, iva)

print(f"La venta es {subtotal}")
print(f"IVA: {iva}")
print(f"Venta con IVA: {total}")










    
