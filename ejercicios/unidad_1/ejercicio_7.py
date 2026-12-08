#El mapa del tesoro
mapa=[     
    [".", ".", ".", ".", "B", "."],
    [".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", "A"],
    [".", ".", ".", ".", ".", "."]


]
filas=len(mapa[0])
columnas=len(mapa)
#recorriendo la matriz  con ciclos aninados
#ciclo externo para menejar filas(i)
for i in range(filas):
    #ciclo externo para manejar columnas(j)
    for j in range(columnas):
        #verificamos sis encontramos  el tesoro
        if mapa[i][j]=="A":
            print(f"tesoro encontrado en la posision [{i}][{j}]") 
        if mapa[i][j]=="B":
            print(f"tesoro encontrado en la posision [{i}][{j}]")







