from datetime  import datetime 

momento = datetime.now()
texto = momento.strftime("%d/%m/%Y a las %H:%M:%S")

print(f"programa  ejecucion el {texto}")


