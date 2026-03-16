# while: repite mientras la condicion sea True
contador = 5
while contador > 2:
    print(contador)
    contador -= 1

# while infinito (usar con cuidado)
# while True:
#     print("loop infinito")

# for: itera sobre una secuencia
palabra = "Python"
for letra in palabra:
    print(letra, end="*")   # P*y*t*h*o*n*

# for con range: itera sobre numeros
for i in range(1, 10):
    if i % 2 == 0:
        print(i)   # imprime solo los pares: 2 4 6 8

# break: sale del loop inmediatamente
texto = "OpenEDG Python Institute"
for letra in texto:
    if letra == "P":
        break
    print(letra, end="")   # imprime "OpenEDG " y para

# continue: salta la iteracion actual y sigue con la siguiente
texto = "pyxpyxpyx"
for letra in texto:
    if letra == "x":
        continue
    print(letra, end="")   # imprime "pypypy" (omite las x)

# else en loops: se ejecuta si el loop termino sin break
n = 0
while n != 3:
    print(n)
    n += 1
else:
    print(n, "-> else del while")   # se ejecuta al terminar

for i in range(0, 3):
    print(i)
else:
    print(i, "-> else del for")   # se ejecuta al terminar

# range(start, stop, step)
for i in range(3):              # 0 1 2  (start=0, step=1 por defecto)
    print(i, end=" ")

for i in range(6, 1, -2):      # 6 4 2  (de 6 a 1, de dos en dos hacia atras)
    print(i, end=" ")