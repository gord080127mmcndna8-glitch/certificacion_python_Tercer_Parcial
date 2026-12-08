import os 
carpeta= os,path.join("catalogo","reportes")
os.makedirs(carpeta,exist_ok=True)
with open(ruta, "w", encoding="utf-8") as archivo:
    archivo.write("producto,cantidad,precio, total\n)
print("Ruta absoluta:", os.path.abspath(ruta))
print("Nombre base:", base)
print("Archivo")
print("carpeta")