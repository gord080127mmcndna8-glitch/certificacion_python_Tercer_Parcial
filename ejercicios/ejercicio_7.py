"""demuestra como crear ,verificar y eliminar un archivo de prueba."""
import os
from tempfile import TemporaryDirectory
#crea una carpeta tempora  que se limpia  al salir del bloque with.
with  TemporaryDirectory() as carpeta:
    #construye la ruta  de borrador.tex dentro de la carpeta  teporal.
    ruta = os.path.join(carpeta, "borrador.text")
    #El modo "x" crea un archivo nuevo y evita  sobrescribir uno existemte.
    with open(ruta, "x",encoding="utf-8") as  archivo:
        archivo.write("prueba de eliminacion\n")


    exists() comprueba si la ruta existe e isfile() si es un archivo.
    print("existe:", os .path.exists(ruta))
    print("es un archivo:",os.path.isfile(ruta))


    #el  bloque  de open () ya cerro el archivo,por lo que podemos eliminarlo
    
