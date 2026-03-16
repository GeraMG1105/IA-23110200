# funciones con diferentes cantidades de parametros
def hola(nombre):
    print("Hola,", nombre)

def hola_todos(nombre1, nombre2):
    print("Hola,", nombre1)
    print("Hola,", nombre2)

def direccion(calle, ciudad, codigo_postal):
    print("Tu direccion es:", calle, "St.,", ciudad, codigo_postal)

hola("Jebron Lames")
hola_todos("Sebastian", "Jaime")
direccion("Colonia Jalisco", "Guadalajara", "45190")

# 3 formas de pasar argumentos:

# 1. posicional: el orden importa
def restar(a, b):
    print(a - b)

restar(5, 2)   #  3
restar(2, 5)   # -3

# 2. keyword (por nombre): el orden no importa
restar(a=5, b=2)   # 3
restar(b=2, a=5)   # 3  (mismo resultado aunque esten volteados)

# 3. mixto: posicional primero, keyword despues
restar(5, b=2)   # 3
# restar(a=5, 2)  # SyntaxError! los posicionales no pueden ir despues de keywords

# valor por defecto: se usa si no se pasa ese argumento
def nombre(primer_nombre, apellido="Moreno"):
    print(primer_nombre, apellido)

nombre("Andres")             # Andy Smith  (usa el valor por defecto)
nombre("Sam", "Bolillo") # Betty Johnson (reemplaza el valor por defecto)