try:
    #Declarando una lista 
    materias=[ "Programacion", "Filosofia", "Matematicas", " Ingles"]
    print(materias[0])
    materias.append("Lengua y Comunicacion")
    print(materias)
    materias[1]="Biologia"
    print(materias)
    materias.remover("matematicas")
    print(materias)
except IndexError:
    print("Indice incorrecto")

