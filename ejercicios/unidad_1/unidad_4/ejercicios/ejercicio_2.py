entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "1", "100")
total_piezas = 0
entradas_aceptadas = 0

for entrada in entradas:
    # Eliminamos espacios en blanco al inicio y al final
    dato = entrada.strip()
    
    # Verificamos si el texto contiene solo dígitos (descarta "doce" y "3.5")
    if dato.isdigit():
        cantidad = int(dato)
        
        # Validamos que sea una cantidad positiva y dentro de un límite lógico (ej. 1 a 100)
        if 1 <= cantidad <= 100:
            total_piezas += cantidad
            entradas_aceptadas += 1
            print(f"Entrada aceptada: {cantidad} piezas.")
        else:
            print(f"Entrada rechazada (fuera de rango): '{entrada}'")
    else:
        print(f"Entrada rechazada (no es un entero válido): '{entrada}'")

print("\n--- Resumen ---")
print(f"Entradas aceptadas: {entradas_aceptadas}")
print(f"Total de piezas ingresadas: {total_piezas}")
