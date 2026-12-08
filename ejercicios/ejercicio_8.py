"""Eliminar  y avisar  si  el archivo no existe"""
import os #permiten eliminar un archivo con  os .remove()
try:
    #Busacar el archivo en la carpeta de trabajo  e intentar eliminarlo 
    os .remove("grupo_nuevo.text")
except FileExistsError:
    # Si python  no encuentra  el archivo, muestra  lo siguente
    print("el archivo ya no existe")
