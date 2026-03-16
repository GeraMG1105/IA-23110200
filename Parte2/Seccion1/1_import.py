# importar un modulo completo (forma recomendada)
import math
import os
import sys

# usar entidades del modulo con notacion de punto
resultado = math.sqrt(16)
print(resultado)          # 4.0
print(math.pi)            # 3.14159...

# importar entidades especificas (sin prefijo al usarlas)
from math import sqrt, pi
print(sqrt(25))   # 5.0
print(pi)         # 3.14159...

# importar todo (no recomendado: puede causar conflictos de nombres)
from math import *
print(floor(3.7))   # 3

# renombrar al importar con "as" (util para nombres largos o conflictos)
import numpy as np                        # convencion comun
from math import sqrt as raiz
from math import factorial as fact

print(raiz(9))    # 3.0
print(fact(5))    # 120

# importar multiples entidades renombradas
from math import pi as PI, e as EULER
print(PI)      # 3.14159...
print(EULER)   # 2.71828...

# por que evitar "from modulo import *":
pi = "mi variable pi"
from math import *   # sobreescribe tu variable pi con la del modulo
print(pi)            # 3.14159... (tu variable se perdio)