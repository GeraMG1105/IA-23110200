class Muestra:
    gamma = 0   # variable de clase: existe una sola copia para toda la clase

    def __init__(self):
        self.alpha = 1       # variable de instancia
        self.__delta = 3     # variable de instancia privada

# crear objeto
obj = Muestra()
obj.beta = 2   # variable de instancia agregada desde afuera

# __dict__: diccionario con todas las variables de instancia del objeto
print(obj.__dict__)
# {'alpha': 1, '_Muestra__delta': 3, 'beta': 2}

# las variables de clase no aparecen en __dict__ del objeto
# pero si en el __dict__ de la clase
print(Muestra.__dict__)   # contiene gamma entre otras cosas

# variables de clase: compartidas por todos los objetos
class Contador:
    total = 0   # variable de clase

    def __init__(self, nombre):
        self.nombre = nombre     # variable de instancia
        Contador.total += 1      # modifica la variable de clase

c1 = Contador("uno")
c2 = Contador("dos")
c3 = Contador("tres")
print(Contador.total)   # 3 (todos comparten la misma variable)

# acceder a variable privada desde afuera con nombre "mangled"
print(obj._Muestra__delta)   # 3 (accesible pero no recomendado)

# hasattr(): verifica si un objeto o clase tiene una propiedad
print(hasattr(obj, "alpha"))    # True
print(hasattr(obj, "beta"))     # True
print(hasattr(obj, "gamma"))    # True  (hereda la de clase)
print(hasattr(obj, "omega"))    # False (no existe)

# tambien funciona con clases
print(hasattr(Muestra, "gamma"))   # True
print(hasattr(Muestra, "alpha"))   # False (alpha es de instancia)