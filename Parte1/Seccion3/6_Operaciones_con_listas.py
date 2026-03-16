# asignar una lista a otra variable NO crea una copia
# ambas variables apuntan a la misma lista en memoria
lista1 = ["auto", "bici", "moto"]
lista2 = lista1
del lista1[0]
print(lista2)   # ["bici", "moto"] -> lista2 tambien cambio!

# para copiar una lista se usa slicing [:]
colores = ["rojo", "verde", "naranja"]
copia_completa = colores[:]       # copia toda la lista
copia_parcial  = colores[0:2]     # copia solo una parte
print(copia_completa)   # ['rojo', 'verde', 'naranja']
print(copia_parcial)    # ['rojo', 'verde']

# slicing con indices negativos
lista = ["A", "B", "C", "D", "E"]
print(lista[2:-1])   # ['C', 'D'] (desde indice 2 hasta el penultimo)

# start y end son opcionales en los slices
mi_lista = [1, 2, 3, 4, 5]
print(mi_lista[2:])    # [3, 4, 5] (desde indice 2 hasta el final)
print(mi_lista[:2])    # [1, 2]    (desde el inicio hasta indice 2)
print(mi_lista[-2:])   # [4, 5]    (los ultimos 2 elementos)

# del con slices: elimina una parte o todo el contenido
mi_lista = [1, 2, 3, 4, 5]
del mi_lista[0:2]
print(mi_lista)   # [3, 4, 5]

del mi_lista[:]
print(mi_lista)   # [] (lista vacia, pero sigue existiendo)

# in y not in: verificar si un elemento existe en la lista
mi_lista = ["A", "B", 1, 2]
print("A" in mi_lista)       # True
print("C" not in mi_lista)   # True
print(2 not in mi_lista)     # False
