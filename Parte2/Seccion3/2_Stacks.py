# una pila (stack) sigue el modelo LIFO: ultimo en entrar, primero en salir

# implementacion procedural (problematica: datos expuestos y sin proteccion)
pila = []
pila.append("dato1")   # push
pila.pop()             # pop

# implementacion con OOP (mejor: datos protegidos y logica encapsulada)
class Pila:
    def __init__(self):
        self.__elementos = []   # privado: no accesible desde afuera

    def push(self, dato):
        self.__elementos.append(dato)

    def pop(self):
        if self.esta_vacia():
            print("Error: la pila esta vacia")
            return None
        return self.__elementos.pop()

    def esta_vacia(self):
        return len(self.__elementos) == 0

    def ver_tope(self):
        if self.esta_vacia():
            return None
        return self.__elementos[-1]

    def tamanio(self):
        return len(self.__elementos)


# usar la pila
mi_pila = Pila()
mi_pila.push("primero")
mi_pila.push("segundo")
mi_pila.push("tercero")

print(mi_pila.ver_tope())   # tercero (ultimo en entrar)
print(mi_pila.tamanio())    # 3

print(mi_pila.pop())        # tercero (ultimo en entrar, primero en salir)
print(mi_pila.pop())        # segundo
print(mi_pila.pop())        # primero
print(mi_pila.pop())        # Error: la pila esta vacia

# los atributos privados no son accesibles desde afuera
# print(mi_pila.__elementos)  # AttributeError