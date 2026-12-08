with open ("asistentes.text","r",encoding="utf-8") as archivo:
    #Lee solo la primera linea
    primera = archivo.readline()
    print("primera linea:",repr(primera))
    #Lee todo lo que queda  y lo devielve en una sola cadena.
    resto = archivo.read()
    print("texto resistente:",repr(resto))
    #El cursor ya esta en la final del archivo.
    print("lectura al final:", repr(archivo.readline()))
    #Regresa el cursor al inicio para leer otra  vez
    archivo.seek(0)
    #Recorre las lineas  una por una 
    for linea in archivo:
           print("linea:", linea.rstrip("\n"))

