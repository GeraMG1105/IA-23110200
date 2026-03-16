# iterador: clase con __iter__() y __next__()
class Contador:
    def __init__(self, limite):
        self.limite = limite
        self.actual = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.actual >= self.limite:
            raise StopIteration
        self.actual += 1
        return self.actual

for n in Contador(5):
    print(n, end=" ")   # 1 2 3 4 5

# yield: convierte una funcion en generador
# suspende la ejecucion y devuelve el valor uno a la vez
def generador(limite):
    for i in range(limite):
        yield i * 2

for x in generador(5):
    print(x, end=" ")   # 0 2 4 6 8

# expresion condicional: valor if condicion else otro_valor
print(True if 0 >= 0 else False)   # True
edad = 20
estado = "mayor" if edad >= 18 else "menor"
print(estado)   # mayor

# list comprehension con parentesis -> generador (no carga todo en memoria)
# con corchetes -> lista normal
lista     = [x * 2 for x in range(5)]         # lista completa
generador = (x * 2 for x in range(5))         # generador
for x in generador:
    print(x, end=" ")   # 0 2 4 6 8

# lambda: funcion anonima de una sola expresion
def aplicar(x, f):
    return f(x)

print(aplicar(9, lambda x: x ** 0.5))   # 3.0

# map(): aplica una funcion a cada elemento de una lista
palabras = ["mython", "python", "fell", "on", "the", "floor"]
resultado = list(map(lambda s: s.title(), palabras))
print(resultado)   # ['Mython', 'Python', 'Fell', 'On', 'The', 'Floor']

# filter(): filtra elementos segun una condicion
lista_mixta = [1, "Python", -1, "Monty"]
solo_strings = list(filter(lambda s: isinstance(s, str), lista_mixta))
print(solo_strings)   # ['Python', 'Monty']

# closure: funcion interna que recuerda el contexto donde fue creada
def etiqueta(tag):
    tag_cierre = tag[0] + "/" + tag[1:]
    def inner(texto):
        return tag + texto + tag_cierre
    return inner

negrita = etiqueta("<b>")
print(negrita("Monty Python"))   # <b>Monty Python</b>