# EADD
# Ejercicio 5
import pyfiglet
from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

print("🤓Ejercicio 5")
# Crear una lista con 10 números enteros aleatorios entre 1 y 10
import random
# se crea una lista vacia para almacenar los numeros aleatorios 
lista = []
# el rango es del 1 al 10 para generar 10 numeros aleatorios
for indice in range (1,11):
    lista.append(random.randint(1,10))
    # se agrega el numero generado a la lista
    lista.sort()
# recorre el vector y lo imprime 
    for numero in lista:
        print(numero, " ", end="")