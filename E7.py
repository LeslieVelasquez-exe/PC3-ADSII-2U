#Leslie Pamela Velásquez Tzarax (29)
#Ejercicio #7
#Escribir un programa que pregunte al usuario su renta anual y muestre por pantalla el tipo impositivo que le corresponde.

print("-----Tipo de Impositivo-----") #Mensaje decorativo


renta = int(input("Ingrese su renta anual: ")) #Pedimos el ingreso de la renta

print("Su tipo de impositivo es: ") #Mensaje

if renta > 60000 : #Si la renta es mayor a Q.60, 000.00
    print("45%") #Tipo de impositivo del 45%
elif renta <= 60000 and renta > 35000 : #Si la renta está entre Q 60, 000.00 y Q35, 000.000
    print("30%") #Tipo de impositivo del 30%
elif renta <= 35000 and renta > 20000 : #Si la renta está entre Q35, 000.00 y Q20, 000.00
    print("20%") #Tipo de impositivo del 20%
elif renta <= 20000 and renta >= 10000 : #Si la renta está entre Q20, 000.00 y Q10, 000.00
    print("15%") #Tipo de impositivo del 15%
else : #Si es menor a Q10, 000.00
    print("5%") #Tipo de impositivo del 5