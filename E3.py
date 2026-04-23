#Leslie Pamela Velásquez Tzarax (29)
#Ejercicio #3
#Escribir un programa que pida al usuario dos números y muestre por pantalla su división. 
#Si el divisor es cero el programa debe mostrar un error.

print("-----División-----") #Mensaje decorativo

numero1 = float(input("Ingrese el primero número: ")) #Pedimos el ingreso del número 1
numero2 = float(input("Ingrese el segundo número: ")) #Pedimos edl ingreso del número 2

if numero2 == 0 : #Si el denominador es 0
    print("No se puede dividir entre 0.") #Mensaje de Error
else : #Si es cualquier otro número
    print("El resultado de la división es: ", str(numero1/numero2)) #Se realiza la división