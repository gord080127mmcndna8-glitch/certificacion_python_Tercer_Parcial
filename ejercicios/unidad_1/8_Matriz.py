# creando una matriz
matriz=[
    [5,8,6],#fila 1 x 3 columnas
    [3,9,4],#fila de 2 x 3 columnas
]
#obteniendo el numero  total de filas y columnas
#filas=len(matriz) 
#clumnas=len(matriz)
#ciclo externo  para los indices  de las filas (1)       
for i in range(0,2):
    #ciclo interno  para los indices  de las columnas(j)     
    for j in range(0,2):
        print(f"[{i}][{j}]={matriz[i][j]}")    

