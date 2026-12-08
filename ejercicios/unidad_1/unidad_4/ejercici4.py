texto = input("divisor de 12:")
try:
    print(12/ int(texto))
except ValueError:
    print("Escribiendo un entero")
except ZeroDivisionError:
    print("El divisor debe ser diferente a 0")
    