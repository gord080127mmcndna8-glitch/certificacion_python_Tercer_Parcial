"""Crear un archivo y abrirlo antes de entrar al try"""
archivo=open("registro.txt","w",encoding="uft-8")
try:
    archivo.write("inicio de sesion\n")
finally:
    archivo.close
print(archivo.closed) 
