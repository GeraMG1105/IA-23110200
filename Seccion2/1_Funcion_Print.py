# 1. print() es una funcion incorporada que muestra mensajes en la consola
print("Hola mundo")

# . Las funciones incorporadas siempre estan disponibles, no necesitan importarse
#    Python 3.8 tiene 69 funciones incorporadas (como print, len, input, etc.)

# . Para llamar una funcion se usa su nombre seguido de parentesis
#    Los argumentos van dentro separados por comas
print("Hola,", "mundo!")  # dos argumentos
print()                   # print() vacio imprime una linea en blanco

# . Un programa es una coleccion de instrucciones que se ejecutan una por una
print("Instruccion 1")
print("Instruccion 2")

# . La barra invertida \ es un caracter especial dentro de los strings
#    \n inicia una nueva linea
print("Primera linea\nSegunda linea")

# . Argumentos posicionales: su significado depende de su posicion
print("uno", "dos", "tres")  # se imprimen en orden: uno, dos, tres

# . Argumentos de palabra clave (keyword): se identifican por su nombre, no su posicion
print("Hola", end=" ")   # keyword argument: end
print("mundo")           # continua en la misma linea gracias al end=" "

# . "sep" y "end" personalizan el formato de salida
#    sep define el separador entre argumentos (por defecto es un espacio)
#    end define que imprimir al final (por defecto es \n)
print("H", "E", "L", "L", "O", sep="-")        # salida: H-E-L-L-O
print("sin salto", end=" --> "); print("sigue")  # salida: sin salto -> sigue