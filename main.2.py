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
from E2_DSQA  import Rectangulo, Circulo, probar_figura


def main():
    while True:
        menu = """
        AREA Y PERIMETRO DE FIGURAS GEOMETRICAS

        1- Rectángulo
        2- Circulo
        3- Salir

        Ingrese una Opcion: """

        opcion = input(menu)

        if opcion == '1':
            base = float(input("Ingrese Base: "))
            altura = float(input("Ingrese Altura: "))
            r = Rectangulo(base, altura)
            probar_figura(r)

        elif opcion == '2':
            radio = float(input("Ingrese Radio: "))
            c = Circulo(radio)
            probar_figura(c)

        elif opcion == '3':
            print("Cerrando sistema")
            break

        else:
            print("Opción incorrecta")


if __name__ == '__main__':
    main()