# EADD
# Ejercicio 3

import pyfiglet
from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

print("🤓Ejercicio 3")
# Se crea una lista vacia para almacenar las notas ingresadas
notas = []
# El rango es de 1 a 5, y se van a generar 5 notas
for indice in range (1,6):
    while True:
        # Se colicita que ingrese las notas donde se 
        # valida si es entre 0 y 100
        nota = int(input("✏️Ingrese la nota %d: " % indice))
        # Si la nota es valida, se agrega a la lista de notas
        if nota >=0 and nota <= 100:
            # Se agrega la nota a la lista de notas
            notas.append(nota)
            
            # Mostrar la nota ingresada
            print("❇️Nota ingresada: ", end="")
            for nota in notas:
                print(nota, end=" ")
                print()
                print("🟧Nota media:", sum(notas)/len(notas))
                print("🟨Nota más alta:", max(notas))
                print("🟥Nota más baja:", min(notas))