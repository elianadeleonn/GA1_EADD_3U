# EADD
# Ejercicio 8
import pyfiglet
from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")
print("🤓Ejercicio 8")
nombres = []
edades = []

while True:
    nombre = input("👀Ingrese el nombre del alumno (* para terminar): ")

    if nombre == "*":
        break

    nombres.append(nombre)
    edades.append(int(input("👀Ingrese la edad del alumno: ")))
if len(edades) > 0:
    print("\n🤓Alumnos mayores de edad:")
    for nombre, edad in zip(nombres, edades):
        if edad >= 18:
            print(nombre)
    print("\n🤓Alumnos menores de edad:")
    for nombre, edad in zip(nombres, edades):
        if edad < 18:
            print(nombre)

else:
    print("No se ingresaron alumnos.")