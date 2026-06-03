# EADD
# Ejercicio 7
import pyfiglet
from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

print("🤓 Ejercicio 7")

# Crear listas vacías
lista1 = []
lista2 = []
lista3 = []

# Ingreso de datos para el vector 1
for indice in range(1, 6):
    lista1.append(int(input("✏️Ingrese el elemento %d del vector 1: " % indice)))

# Ingreso de datos para el vector 2
for indice in range(1, 6):
    lista2.append(int(input("Ingrese el elemento %d del vector 2: " % indice)))

# Suma de vectores
for indice in range(0,5):
    lista3.append(lista1[indice] + lista2[indice])

# Mostrar resultado
print("\n✅El resultado de la suma de los vectores es:")
for numero in lista3:
    # Imprimir cada elemento del vector resultante
    print(numero, end=" ")