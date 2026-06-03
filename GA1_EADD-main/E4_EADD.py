# EADD
# Ejercicio 4

import pyfiglet
from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

print("🤓Ejercicio 4")
# Creamos una lista vacia donde se almacenaran los numeros ingresados
lista = []
# se le solicita al usuario ingresar un numero 
numero = int(input("✏️Introduce un número en la lista: "))
# el codigo va a imprimir los numeros ingresados en la lista, hasta que se ingrese un numero negativo
while numero >=0:
    lista.append(numero)
    numero = int(input("✏️Introduce un número en la lista: "))

for numero in lista:
    print(numero, end=" ")

