# sort(): ordena la lista de menor a mayor (modifica la lista original)
lst = [5, 3, 1, 2, 4]
print(lst)        # [5, 3, 1, 2, 4]
lst.sort()
print(lst)        # [1, 2, 3, 4, 5]

# tambien funciona con strings (orden alfabetico)
nombres = ["Carlos", "Ana", "Luis", "Beto"]
nombres.sort()
print(nombres)    # ['Ana', 'Beto', 'Carlos', 'Luis']

# reverse(): invierte el orden de la lista (no ordena, solo voltea)
lst = [5, 3, 1, 2, 4]
lst.reverse()
print(lst)        # [4, 2, 1, 3, 5]

# combinando ambos: ordenar de mayor a menor
lst = [5, 3, 1, 2, 4]
lst.sort()
lst.reverse()
print(lst)        # [5, 4, 3, 2, 1]