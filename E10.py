#Leslie Pamela Velásquez Tzarax (29)
#Ejercicio #10
#La pizzería Bella Napoli ofrece pizzas vegetarianas y no vegetarianas a sus clientes.
#Escribir un programa que pregunte al usuario si quiere una pizza vegetariana o no, y
#en función de su respuesta le muestre un menú con los ingredientes disponibles para que elija. 

print("-----Pizzería Bella Napoli-----") #Mensaje decorativo

#True = Sí | False = No
vegetariana = bool(input("¿Quiere pizza vegetariana?")) #Preguntamos si quiere pizza vegetariana
v = "" #Variable que indica si la pizza es vegetariana o no
i = "" #Variable que indica el ingrediente

if vegetariana : #Si es vegetariana
    #Se muestra el menú de pizza
    print("Ingredientes de pizza vegetariana: ")
    print("1. Pimiento.")
    print("2. Tofu.")
    print("----------------------------------------------")
    print("Ingrese el número del ingrediente que desee.")
    #Pedimos el número de ingrediente
    ingrediente = int(input())
    v = "Vegetariana" #Establecemos que la pizza es vegetariana
    if ingrediente == 1 : #Si el número es 1
        i = "Pimiento."  #Se establece que el ingrediente es "Pimiento"
    elif ingrediente == 2 : #Si el número es 2
        i = "Tofu." #Se establece que el ingrediente es "Tofu"
    else :  #Si no es ni uno, ni dos
        print("Opción inválida.") #Mensaje de Error
# Si no es vegetariano
else :
    #Se muestra el menú de la pizza no vegetariana
    print("Ingredientes de pizza no vegetariana: ")
    print("1. Peperoni.")
    print("2. Jamón.")
    print("3. Salmón.")
    print("----------------------------------------------")
    print("Ingrese el número del ingrediente que desee.")
    #Pedimos el número de ingredientes
    ingrediente = int(input())
    #Establecemos que la pizza no es vegetariana
    v = "No Vegetariana"
    if ingrediente == 1 : #Si el número es 1
        i = "Peperoni."  #Se establece que el ingrediente es "Peperoni"
    elif ingrediente == 2 : #Si el número es 2
        i = "Jamón." #Se establece que le ingrediente es "Jamón"
    elif ingrediente == 3 : #Si el número es 3
        i = "Salmón." #Se establece que el ingrediente es "Salmón"
    else : #Si no es uno, ni dos, ni tres
        print("Opción inválida.") #Mensaje de Error

#Imprimimos el resultado.
print("----------------------------------------------")
print("La pizza elegida es: ", v) #Imrpimimos si la pizza es vegetariana o no
print("Lleva los siguientes ingredientes: ") #Mensaje de menú de ingredientes
print("* Mozzarella.") #Queso Mozzarella
print("* Tomate.") #Salsa de Tomate
print("* ", i) #Se imprime el ingrediente que se escogió en el menú.
