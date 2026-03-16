# una clase es una plantilla para crear objetos
class Animal:
    pass

# crear un objeto (instancia) de la clase
mi_animal = Animal()
print(type(mi_animal))   # <class '__main__.Animal'>

# clase con propiedades y metodos
class Perro:
    # __init__: constructor, se ejecuta al crear el objeto
    def __init__(self, nombre, raza):
        self.nombre = nombre   # propiedad
        self.raza = raza       # propiedad

    # metodo: funcion dentro de la clase
    def ladrar(self):
        print(self.nombre, "dice: Guau!")

    def describir(self):
        print(f"Soy {self.nombre}, soy un {self.raza}")

# crear objetos de la clase Perro
perro1 = Perro("Max", "Labrador")
perro2 = Perro("Luna", "Beagle")

perro1.ladrar()      # Max dice: Guau!
perro2.describir()   # Soy Luna, soy un Beagle

# herencia: una clase que deriva de otra
# Perro es subclase, Animal es superclase
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def comer(self):
        print(self.nombre, "esta comiendo")

class Perro(Animal):   # Perro hereda de Animal
    def ladrar(self):
        print(self.nombre, "dice: Guau!")

class Gato(Animal):    # Gato hereda de Animal
    def maullar(self):
        print(self.nombre, "dice: Miau!")

# los objetos heredan los metodos de la superclase
perro = Perro("Max")
gato = Gato("Mishi")

perro.comer()    # Max esta comiendo  (heredado de Animal)
perro.ladrar()   # Max dice: Guau!   (propio de Perro)
gato.comer()     # Mishi esta comiendo
gato.maullar()   # Mishi dice: Miau!