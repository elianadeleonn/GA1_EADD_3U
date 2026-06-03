# EADD
# Ejercicio 6

import pyfiglet
from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

print("🤓Ejercicio 6")

dias = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

n_mes = ["enero", "febrero", "marzo", "abril", "mayo", "junio",
         "julio", "agosto", "septiembre", "octubre",
         "noviembre", "diciembre"]

while True:
    mes = int(input("👀 Ingrese el mes: "))

    if mes < 1 or mes > 12:
        print("✖️ Mes incorrecto, ingrese un número del 1 al 12")
    else:
        break

print("🗓️ El mes de", n_mes[mes-1], "tiene", dias[mes-1], "días")