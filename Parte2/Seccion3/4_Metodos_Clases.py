class Animal:
    def __init__(self, nombre, especie):
        self.nombre = nombre       # self identifica al objeto actual
        self.especie = especie
        # __init__ no puede retornar nada (solo None)

    def describir(self):
        print(f"Soy {self.nombre}, un {self.especie}")

    def info_clase(self):
        print("Clase:", Animal.__name__)      # nombre de la clase
        print("Modulo:", Animal.__module__)   # modulo donde esta definida
        print("Superclases:", Animal.__bases__)  # clases padre

# crear objeto e invocar metodos
perro = Animal("Max", "perro")
perro.describir()     # Soy Max, un perro
perro.info_clase()
# Clase: Animal
# Modulo: __main__
# Superclases: (<class 'object'>,)  -> toda clase hereda de object por defecto

# __name__, __module__, __bases__ son de la clase, no del objeto
print(Animal.__name__)     # Animal
print(Animal.__module__)   # __main__
print(Animal.__bases__)    # (<class 'object'>,)

# ejemplo con herencia
class Perro(Animal):
    def __init__(self, nombre):
        Animal.__init__(self, nombre, "perro")  # llama al constructor padre

    def ladrar(self):
        print(self.nombre, "dice: Guau!")

class Gato(Animal):
    pass

print(Perro.__bases__)   # (<class 'Animal'>,)  -> superclase es Animal
print(Gato.__bases__)    # (<class 'Animal'>,)

rex = Perro("Rex")
rex.describir()   # Soy Rex, un perro  (heredado de Animal)
rex.ladrar()      # Rex dice: Guau!