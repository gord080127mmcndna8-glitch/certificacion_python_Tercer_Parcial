#cadenas  y concatenacion con (+) 
cadena1='hola'
cadena2="mundo"
multilinea="""esto es una cadena
de varias lineas"""
print(cadena1 +cadena2 + multilinea)
#cadenas y repeticion
eco="ja"*3
print(eco)
#cambia unacadena  de mayusculas  a minisculas
tu_nombre="Diana"
print(tu_nombre.upper())
#cambia una cadena de mayusculas aminusculas 
print(tu_nombre.lower())
#reemplazar texto en una cadena 
frase="me gista programacion"
print(frase.replace("programacion","ciencias"))
#formato de concatenar cadenas de valores(f-string)
edad=16
nombre='Diana'
mensaje=f"hola me llamo{nombre}y tengo\n{edad}años"
print(mensaje)
#contar los caracteres de una cadena 
texto="¡felicidades  por  continiar en el CECY!"
cantidad_caracteres=len(texto)
print(cantidad_caracteres)
#comprobando  si un texto contiene una palabla 
oracion = "aprender python es divertido"
if "java" in oracion:
    print("encontrado")

    print("encontrado")
else:
    print("no esta")
#validar contenido de una cadena
ncadena="a19"
print(ncadena.isalpha())#true
print(ncadena.isalpha())#false
