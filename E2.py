#Leslie Pamela Velásquez Tzarax (29)
#Ejercicio #2
#Escribir un programa que almacene la cadena de caracteres contraseña en una variable,
#pregunte al usuario por la contraseña e imprima por pantalla si la contraseña introducida 
#por el usuario coincide con la guardada en la variable sin tener en cuenta mayúsculas y minúsculas.

print("-----Contraseña-----") #Mensaje decorativo

contraseña_correcta = "PATO123" #Contraseña predefinida.
contraseña = input("Ingrese la contraseña: ").upper() #Pedimos el ingreso de la contraseña

if contraseña == contraseña_correcta : #Si la contraseña es correcta
    print("Bienvenido al sistema.") #Mensaje de bienvenida
else : #Si es incorrecta
    print("Contraseña incorrecta. Intente de nuevo") #Mensaje de error
