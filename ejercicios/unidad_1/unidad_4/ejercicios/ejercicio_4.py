def convertir_cm_a_m(texto):
    try:
        # Intentamos convertir el texto a número decimal
        centimetros = float(texto)
    except ValueError:
        # Se ejecuta si ocurre un error en la conversión (ej. "dos")
        print(f"Aviso: '{texto}' no es un dato numérico válido.")
    else:
        # Se ejecuta SOLO si el bloque try no tuvo errores
        metros = centimetros / 100
        print(f"{centimetros} cm equivalen a {metros} m")
    finally:
        # Se ejecuta SIEMPRE, haya habido error o no
        print("--- Proceso de conversión finalizado ---\n")

# --- Pruebas solicitadas ---
convertir_cm_a_m("250")
convertir_cm_a_m("dos")
