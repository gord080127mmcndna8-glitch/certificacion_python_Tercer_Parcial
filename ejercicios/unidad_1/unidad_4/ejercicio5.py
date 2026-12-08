texto  = input("Numero entero:")
try:
    numero= int(texto)
except ValueError:
    print("El dato no es un entero")
else:
    print(f"El doble es {numero*2}")
    