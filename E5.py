#Leslie Pamela Velásquez Tzarax (29)
#Ejercicio #5
#Para tributar un determinado impuesto se debe ser mayor de 16 años y tener unos ingresos iguales o
#superiores a 1000 € mensuales. Escribir un programa que pregunte al usuario su edad y sus ingresos mensuales
#y muestre por pantalla si el usuario tiene que tributar o no.

print("-----Tributar-----") #Mensaje decorativo


edad = int(input("Ingrese su edad: ")) #Pedimos el ingreso de la edad
ingresos = float(input("Ingrese sus ingresos mensuales: ")) #Pedimos los ingresos mensuales

if edad > 16 and ingresos >= 1000 : #Si es mayor de 16 años y tiene ingresos mayores o iguales a 1000
    print("Debe tributar.") #Mensaje de tributar
else : # Si no
    print("No debe tributar.") #Mensaje de no tributar