# Operadores logicos: and, or, not
print(True and True)    # True  (ambos deben ser True)
print(True and False)   # False
print(True or False)    # True  (al menos uno debe ser True)
print(False or False)   # False
print(not True)         # False (invierte el valor)
print(not False)        # True

# uso practico con variables
x = 5
print(x > 0 and x < 10)   # True  (x esta entre 0 y 10)
print(x < 0 or x > 3)     # True  (al menos una es True)
print(not x == 5)          # False (x si es 5)

# Operadores a nivel de bits (bitwise)
x = 15   # 0000 1111 en binario
y = 16   # 0001 0000 en binario

# & and: solo 1 donde ambos tienen 1
print(x & y)    # 0  -> 0000 0000

# | or: 1 donde cualquiera tiene 1
print(x | y)    # 31 -> 0001 1111

# ~ not: invierte todos los bits
print(~x)       # -16 (complemento a dos)

# ^ xor: 1 donde los bits son diferentes
print(x ^ y)    # 31 -> 0001 1111

# >> desplazamiento a la derecha (divide entre 2 por cada posicion)
print(y >> 1)   # 8  -> 0000 1000

# << desplazamiento a la izquierda (multiplica por 2 por cada posicion)
print(y << 3)   # 128 -> 1000 0000