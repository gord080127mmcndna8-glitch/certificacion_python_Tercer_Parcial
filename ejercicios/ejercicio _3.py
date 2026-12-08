#Definir  texto basev con{}
plantilla="{}| subtotal|{:.2f}"
cliente="luis"
subtotal=300.60
expresion=plantilla.format(cliente,subtotal)
print(expresion)
