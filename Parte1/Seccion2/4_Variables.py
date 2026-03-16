# Una variable es un espacio en memoria con nombre para guardar valores
# se crea automaticamente al asignarle un valor por primera vez
x = 10
nombre = "Python"

# Los identificadores (nombres) deben:
# - empezar con letra o guion bajo
# - no ser una palabra reservada de Python
_variable = 1
miVariable = 2
variable3 = 3
# 3variable = 0  # incorrecto, no puede empezar con numero
# for = 1        # incorrecto, es palabra reservada

# Python es dinamicamente tipado, no necesitas declarar el tipo
var = 1        # entero
var = "hola"   # ahora es string, sin problema

# Operadores de asignacion compuesta (shortcuts)
var = 10
var += 1   # var = var + 1  -> 11
var -= 2   # var = var - 2  -> 9
var *= 3   # var = var * 3  -> 27
var /= 5   # var = var / 5  -> 5.4
print(var)

# Puedes reasignar variables cuantas veces quieras
var = 2
print(var)   # 2
var = 3
print(var)   # 3
var += 1
print(var)   # 4

# Combinar texto y variables con +
var = "007"
print("Agente " + var)   # Agente 007