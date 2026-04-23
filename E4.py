#Leslie Pamela Velásquez Tzarax (29)
#Ejercicio #4
#Escribir un programa que pida al usuario un número entero y muestre por pantalla si es par o impar.

print("-----Par o Impar-----") #Mensaje decorativo

numero = int(input("Ingrese un número entero: ")) #Pedimos el ingreso del número

if numero % 2 == 0 : #Si es divisible dentro de 2
    print("Su número es par.") #Imprime mensaje
else : #Si no es divisible
    print("Su número es impar.") #Imprime mensaje