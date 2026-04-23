#Leslie Pamela Velásquez Tzarax (29)
#Ejercicio #9
#Escribir un programa para una empresa que tiene salas de juegos para todas las edades y
#quiere calcular de forma automática el precio que debe cobrar a sus clientes por entrar.
#El programa debe preguntar al usuario la edad del cliente y mostrar el precio de la entrada. 

print("-----Sala de Juegos-----") #Mensaje decorativo

edad = int(input("Ingrese su edad: ")) #Pedimos el ingreso de la edad

if edad < 4 and edad >= 0: #Si la edad es menor a 4 y mayor o igual a 0
    print("Entrada gratis.") #Entrada gratis
elif edad >= 4 and edad <= 18 : #Si la edad es mayor o igual a 4 y menor o igual a 18
    print("Debe pagar 5$.") #Costo de 5$
elif edad > 18 : #Si la edad es mayor a 18
    print("Debe pagar 10$.") #Costo de 10$
else : #Si la edad es negativa
    print("Edad no válida.") #Mensaje de Error