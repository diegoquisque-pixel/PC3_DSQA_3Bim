import pyfiglet
from colorama import init, Fore, Back, Style

init()

# Alonzo = Amarillo
titulo = pyfiglet.figlet_format("ALONZO")
print(titulo)
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.RED + "Texto en color ")
print("😹😹")

# Diego quisque
from E1_DSQA import Perro, Gato, probar_animal


def main():
    while True:
        menu = """
        PROGRAMA DE ANIMALES
        1 - Crear Perro
        2 - Crear Gato
        3 - Salir

        Ingrese una opción: """

        opcion = input(menu)

        if opcion == '1':
            nombre = input("Ingrese el nombre del perro: ")
            raza = input("Ingrese la raza del perro: ")
            perro = Perro(nombre, raza)
            probar_animal(perro)

        elif opcion == '2':
            nombre = input("Ingrese el nombre del gato: ")
            color = input("Ingrese el color del gato: ")
            gato = Gato(nombre, color)
            probar_animal(gato)

        elif opcion == '3':
            print("Cerrando sistema...")
            break

        else:
            print("Opción incorrecta, intente de nuevo.")


if __name__ == '__main__':
    main()