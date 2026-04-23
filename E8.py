#Leslie Pamela Velásquez Tzarax (29)
#Ejercicio #8
#Escribir un programa que lea la puntuación del usuario e indique su nivel de rendimiento, así como 
#la cantidad de dinero que recibirá el usuario.

print("-----Puntuación-----") #Mensaje decorativo


puntuacion = float(input("Ingrese la puntuación del empleado: ")) #Pedimos el ingreso de la puntuación

if puntuacion == 0 : #Si es 0
    print("Inaceptable. | Dinero conseguido: ", 2400 * 0) #Inaceptable
elif puntuacion == 0.4 : #Si es 0.4
    print("Aceptable.  | Dinero conseguido: ", 2400 * 0.4) #Aceptable
elif puntuacion >= 0.6 : #Si es mayor o igual a 0.6
    print("Meritorio.  | Dinero conseguido: ", 3400 * puntuacion) #Meritorio
else : #Si no es el caso
    print("Puntuación inválida.") #Mensaje de Error