#Leslie Pamela Velásquez Tzarax (29)+
#Ejercicio #6
#Los alumnos de un curso se han dividido en dos grupos A y B de acuerdo al sexo y el nombre. El grupo A esta formado
#por las mujeres con un nombre anterior a la M y los hombres con un nombre posterior a la N y el grupo B por el resto.
#Escribir un programa que pregunte al usuario su nombre y sexo, y muestre por pantalla el grupo que le corresponde.

print("-----Grupo A o B-----") #Mensaje decorativo


nombre = input("Ingrese su nombre: ").upper() #Pedimos el ingreso del nombre
sexo = input("Ingrese su sexo: ").upper() #Pedimos el ingreso del sexo

if nombre <= "M" and sexo == "FEMENINO" : #Si es una mujer y su nombre comienza con las letras antes de M
    print("Grupo A.") #Pertenece al grupo A
elif nombre >= "N" and sexo == "MASCULINO" : #Si es un hombre y su nombre comienza con las letras después de la N
    print("Grupo A.") #Pertenece al grupo A
else : #Si no entra en ninguna de esas categorías
    print("Grupo B.") #Pertenece al grupo B 