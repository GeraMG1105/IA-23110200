# Operadores de comparacion: ==, !=, >, <, >=, <=
# todos devuelven True o False
x, y, z = 0, 1, 0
print(x == z)   # True  (iguales)
print(x == y)   # False
print(x != y)   # True  (diferentes)
print(y > x)    # True  (mayor que)
print(x < y)    # True  (menor que)
print(x >= z)   # True  (mayor o igual)
print(y <= z)   # False (menor o igual)

# if simple: ejecuta el bloque solo si la condicion es True
x = 10
if x == 10:
    print("x es igual a 10")

# varios if independientes: cada uno se evalua por separado
if x > 5:
    print("x es mayor que 5")
if x < 10:
    print("x es menor que 10")
if x == 10:
    print("x es igual a 10")

# if-else: si la condicion es False ejecuta el else
if x < 10:
    print("x es menor que 10")
else:
    print("x es mayor o igual a 10")

# if-elif-else: evalua condiciones en orden, ejecuta la primera True
if x == 10:       # True -> entra aqui
    print("x == 10")
elif x > 5:       # no se evalua porque el if ya fue True
    print("x > 5")
else:
    print("ninguna condicion se cumplio")

# if anidados: condicionales dentro de otros condicionales
if x > 5:            # True -> entra
    if x == 6:       # False
        print("x == 6")
    elif x == 10:    # True -> entra aqui
        print("x == 10")
    else:
        print("otro valor")
else:
    print("x es 5 o menos")