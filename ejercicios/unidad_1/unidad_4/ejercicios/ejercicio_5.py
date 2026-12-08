entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "1", "100")
total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    try:
        # Intentamos convertir a entero (int limpia automáticamente espacios como " 8 ")
        cantidad = int(texto)
    except ValueError:
        # Se ejecuta si el texto no es un entero válido ("doce", "3.5")
        print(f"Rechazada '{texto}': no es un número entero válido.")
    else:
        # Se ejecuta solo si la conversión fue exitosa; aplicamos reglas de negocio
        if 1 <= cantidad <= 100:
            total_piezas += cantidad
            entradas_aceptadas += 1
            print(f"Aceptada: {cantidad} piezas.")
        else:
            print(f"Rechazada '{texto}': fuera de rango (debe ser entre 1 y 100).")
    finally:
        # Se ejecuta en cada iteración, haya sido aceptada o rechazada
        print("-> Registro procesado.\n")

print("=== RESUMEN FINAL DEL ALMACÉN ===")
print(f"Entradas aceptadas: {entradas_aceptadas}")
print(f"Total de piezas ingresadas: {total_piezas}")
