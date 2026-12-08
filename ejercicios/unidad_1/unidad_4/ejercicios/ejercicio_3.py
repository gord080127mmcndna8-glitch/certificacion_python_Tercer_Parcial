def repartir(total, personas_texto):
    try:
        # Intentamos convertir el texto a entero (fallará con "5.5")
        personas = int(personas_texto)
        
        # Intentamos realizar la división entera o normal (fallará con "0")
        resultado = total / personas
        return resultado
        
    except ValueError:
        print(f"Excepción capturada (ValueError): '{personas_texto}' no es un número entero válido.")
        return None
        
    except ZeroDivisionError:
        print("Excepción capturada (ZeroDivisionError): No se puede repartir entre 0 personas.")
        return None

# --- Pruebas solicitadas ---
print("1. Prueba repartir(20, '5'):")
res1 = repartir(20, "5")
print("   Devuelve:", res1, "\n")

print("2. Prueba repartir(20, '0'):")
res2 = repartir(20, "0")
print("   Devuelve:", res2, "\n")

print("3. Prueba repartir(20, '5.5'):")
res3 = repartir(20, "5.5")
print("   Devuelve:", res3, "\n")
