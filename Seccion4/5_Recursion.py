# recursion: una funcion que se llama a si misma
# debe tener un caso base para no repetirse infinitamente

def factorial(n):
    if n == 1:              # caso base: cuando llega a 1, para
        return 1
    else:
        return n * factorial(n - 1)   # se llama a si misma con n-1

print(factorial(4))   # 4 * 3 * 2 * 1 = 24

# como funciona paso a paso:
# factorial(4) -> 4 * factorial(3)
# factorial(3) -> 3 * factorial(2)
# factorial(2) -> 2 * factorial(1)
# factorial(1) -> 1  (caso base, para aqui)
# resultado: 4 * 3 * 2 * 1 = 24

# otro ejemplo: suma recursiva
def suma(n):
    if n == 0:        # caso base
        return 0
    return n + suma(n - 1)

print(suma(5))   # 5 + 4 + 3 + 2 + 1 + 0 = 15

# ventajas: codigo limpio y elegante
# desventajas: consume mas memoria, puede causar errores si no tiene caso base
# def infinita(n):
#     return n * infinita(n - 1)  # sin caso base -> RecursionError