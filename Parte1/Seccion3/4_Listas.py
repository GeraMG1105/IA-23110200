# una lista guarda multiples valores en orden, puede mezclar tipos
mi_lista = [1, None, True, "soy un string", 256, 0]

# indexacion: acceder por posicion (empieza en 0, negativo desde el final)
print(mi_lista[3])    # soy un string
print(mi_lista[-1])   # 0

# actualizar un elemento
mi_lista[1] = "?"
print(mi_lista)   # [1, '?', True, 'soy un string', 256, 0]

# insert(pos, valor): inserta en una posicion especifica
# append(valor): agrega al final
mi_lista.insert(0, "primero")
mi_lista.append("ultimo")
print(mi_lista)

# listas anidadas: una lista dentro de otra
anidada = [1, "a", ["lista", 64, [0, 1], False]]
print(anidada[2])      # ['lista', 64, [0, 1], False]
print(anidada[2][0])   # lista

# del: elimina un elemento o toda la lista
mi_lista = [1, 2, 3, 4]
del mi_lista[2]
print(mi_lista)   # [1, 2, 4]
# del mi_lista    # elimina la lista completa

# iterar una lista con for
colores = ["blanco", "morado", "azul", "amarillo", "verde"]
for color in colores:
    print(color)

# len(): devuelve la cantidad de elementos
print(len(colores))   # 5
del colores[2]
print(len(colores))   # 4

# diferencia entre funcion y metodo
# funcion: resultado = funcion(argumento)
print(len(colores))

# metodo: resultado = dato.metodo(argumento)
colores.append("rojo")
print(colores)