# Definir nombre edad peso
plantilla = "|nombre|{}|edad| {}|peso| {:.2f}"
nombre = "diana"
edad = 16
peso = 50.0

expresion = plantilla.format(nombre, edad, peso)
print(expresion)

