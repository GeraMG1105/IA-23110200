# Una expresion es cualquier combinacion que produce un valor
1 + 2        # expresion simple
x = 10       # asignacion

# Operadores aritmeticos basicos
print(x + 3)   # suma        -> 13
print(x - 3)   # resta       -> 7
print(x * 3)   # multiplicacion -> 30
print(x / 3)   # division clasica (siempre devuelve float) -> 3.333...
print(x % 3)   # modulo (residuo) -> 1
print(x ** 3)  # exponente   -> 1000
print(x // 3)  # division entera (redondea hacia abajo) -> 3

# Operadores unarios: actuan sobre un solo valor
print(-x)   # negativo -> -10
print(+x)   # positivo -> 10

# Operadores binarios: actuan sobre dos valores
print(4 + 5)
print(12 % 5)

# Jerarquia de prioridad (de mayor a menor):
# 1. ** (exponente)
# 2. unario + y -
# 3. * / %
# 4. + y - binarios
print(2 + 3 * 4)     # -> 14  (no 20, * va primero)
print(4 ** -1)       # -> 0.25 (unario - se aplica antes)

# Los parentesis siempre se calculan primero
print(15 - 1 * (5 * (1 + 2)))   # -> 0

# El exponente usa asociatividad de derecha a izquierda
print(2 ** 2 ** 3)   # -> 256  (es 2 ** 8, no 4 ** 3)