# EADD
# Ejercicio 9

import pyfiglet
from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

print("🤓Ejercicio 9")

# Creamos una lista vacia donde se van a almacenar las temperaturas
temperaturas = []
# seleccionadmos el rango de 1 a 5 
for indice in range (1,6):
    temperatura=[]
    # se solicita que ingrese las temperaturas maximas y minimas 
    temperatura.append(int(input("Día %d, temperatura maxima: " % indice)))
    temperatura.append(int(input("Día %d, temperatura minima: " % indice)))
    temperaturas.append(temperatura)

    # se muestra la temperatura media
    print("🌡️Temperatura media")
# se recorre la lista de temperaturas y se imprimen 
    indice = 1
    for temperatura in temperaturas:
        print("Día %d, temperatura media: %f:"%(indice,sum(temperatura)/len(temperatura)))
        indice = indice + 1


temp_min = temperaturas [0][1];
for temperatura in temperaturas:
    if temperatura [1] < temp_min:
        temp_min = temperatura [1]

        print("🤓Dias en donde hubo menos temperatura:")
        indice = 1
        for temperatura in temperaturas:
            if temperatura [1] == temp_min:
                print("Día %d" % indice)
            indice = indice + 1

            temperaturass = False
            print("🤓Días en donde hubo más temperatura:")
            temp_max = int(input("✏️Ingrese la temperatura:"))
            indice = 1
            for temperatura in temperaturas:
                if temperatura [0] > temp_max:
                    print("Día %d" % indice)
                    temperaturass = True
                indice = indice + 1
                if not temperaturass:
                    print("✖️No hubo días con temperatura mayor a %d" % temp_max)
