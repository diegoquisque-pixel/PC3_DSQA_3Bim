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
# POO en Python / Ejercicio Clase Universidad

class Universidad:
    def __init__(self, Nombre):
        self.Nombre = Nombre

# Clase Carrera (especialidad del estudiante)
class Carrera:
    def carrera(self, especialidad):
        self.especialidad = especialidad

# Clase Estudiante que hereda de Universidad y Carrera
class Estudiante(Universidad, Carrera):
    def datos(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        # Imprimir los datos completos del estudiante
        print(f"El nombre del estudiante es {self.nombre}, tiene {self.edad} años, "
              f"su especialidad es {self.especialidad}. Estudia en la Universidad {self.Nombre}.")

# Crear objeto Estudiante
persona = Estudiante("Harvard")

# Asignar la especialidad
persona.carrera("Ingeniería Mecatrónica")

# Asignar nombre y edad, e imprimir
persona.datos(nombre="Mike", edad=19)