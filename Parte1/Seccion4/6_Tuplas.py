# tuple: coleccion ordenada e inmutable (no se puede modificar)
mi_tuple = (1, 2, True, "un string", (3, 4), [5, 6], None)
print(mi_tuple)

# tuple vacio
tuple_vacio = ()
print(type(tuple_vacio))   # <class 'tuple'>

# tuple de un solo elemento: necesita la coma obligatoriamente
un_elemento = ("uno",)     # con parentesis y coma
un_elemento2 = "uno",      # sin parentesis, solo coma
no_es_tuple = "uno"        # sin coma -> es un string, no tuple
print(type(un_elemento))   # <class 'tuple'>
print(type(no_es_tuple))   # <class 'str'>

# acceder por indice igual que las listas
mi_tuple = (1, 2.0, "string", [3, 4], (5,), True)
print(mi_tuple[3])   # [3, 4]

# los tuples son inmutables: no se pueden modificar
# mi_tuple[2] = "guitarra"  # TypeError!

# si se puede eliminar el tuple completo
mi_tuple = (1, 2, 3)
del mi_tuple
# print(mi_tuple)   # NameError: ya no existe

# iterar un tuple
tuple_1 = (1, 2, 3)
for elem in tuple_1:
    print(elem)

# in y not in
tuple_2 = (1, 2, 3, 4)
print(5 in tuple_2)       # False
print(5 not in tuple_2)   # True

# len(): cantidad de elementos
print(len(tuple_2))   # 4

# unir y multiplicar tuples
tuple_3 = tuple_1 + tuple_2    # une los dos
tuple_4 = tuple_1 * 2          # repite el tuple
print(tuple_3)   # (1, 2, 3, 1, 2, 3, 4)
print(tuple_4)   # (1, 2, 3, 1, 2, 3)

# convertir lista a tuple y viceversa
mi_lista = [2, 4, 6]
mi_tuple = tuple(mi_lista)    # lista -> tuple
print(type(mi_tuple))         # <class 'tuple'>

tup = (1, 2, 3)
mi_lista = list(tup)          # tuple -> lista
print(type(mi_lista))         # <class 'list'>