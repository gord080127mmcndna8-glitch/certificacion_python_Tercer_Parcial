#ejemplo con x  crea un archivo  nuevo, si el archivo
#ya existe  se genera  un error
try:
    with open("asistentes.txt","x" , encoding="utf-8") as archivo:
        archivo.write("hola queridos alumnos del 306\n")
        print(" es un gusto  programar con ustedes")
except FileExistsError:    
    print("El archivo ya existe")
