texto=input("¿cuantos boletos necesitas?")
try:
    cantidad=int(texto)
    print(f"boletos solicitados:{cantidad}")
except ValueError:
    print(f"escribe un numero emtero")
print("fin del registro")
