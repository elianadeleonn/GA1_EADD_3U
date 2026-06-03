# EADD 
# Ejercicio 1

import pyfiglet
from colorama import init, Fore, Back, Style
import pyfiglet
titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

print("🤓Ejercicio 1")
# Crear una lista con 10 valores enteros aleatorios
import random
# este codigo va a imprimir el numero, su cuadrado y el cubo
lista = []
# el rango es de 1 a 10, y se van a generar 10 numeros
for indice in range (1,11):
    lista.append(random.randint(1,10))
# 
for numero in lista:
    print(numero, " ", numero ** 2, " ", numero ** 3)
