# EADD
# Ejercicio 2
import pyfiglet
from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

print("🤓Ejercicio 2")
# Crear una lista con 5 cadenas
# ingresadas por el usuario e imprimirlas en orden inverso
lista1 =[]
lista2 = []
# el rango es de 1 a 5, y se van a generar 5 cadenas    
for indice in range (1,6):
    lista1.append(input("👀Ingrese la cadena %d: " % indice ))
# el codigo va a imprimir las cadenas en orden inverso
    lista2 = lista1[::-1]

    for cadena in lista2:
        print(cadena)