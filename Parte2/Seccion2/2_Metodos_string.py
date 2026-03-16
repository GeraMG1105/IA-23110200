texto = "  hola mundo en python  "

# capitalize(): primera letra mayuscula, resto minusculas
print("hola mundo".capitalize())   # Hola mundo

# center(): centra el texto en un campo de ancho dado
print("hola".center(20))           # "        hola        "
print("hola".center(20, "*"))      # "********hola********"

# count(): cuenta apariciones de una subcadena
print("banana".count("a"))         # 3

# join(): une elementos de una lista/tupla en un string
print(", ".join(["uno", "dos", "tres"]))   # uno, dos, tres
print("-".join(("a", "b", "c")))           # a-b-c

# lower() y upper(): convierte a minusculas o mayusculas
print("Python".lower())   # python
print("Python".upper())   # PYTHON

# lstrip(), rstrip(), strip(): elimina espacios
print(texto.lstrip())    # elimina espacios al inicio
print(texto.rstrip())    # elimina espacios al final
print(texto.strip())     # elimina ambos lados

# replace(): reemplaza una subcadena por otra
print("hola mundo".replace("mundo", "Python"))   # hola Python

# rfind(): busca desde el final del string
print("abcabc".rfind("b"))   # 4 (ultima aparicion)

# split(): divide el string por un delimitador
print("uno,dos,tres".split(","))     # ['uno', 'dos', 'tres']
print("hola mundo".split())          # ['hola', 'mundo']

# swapcase(): intercambia mayusculas y minusculas
print("Hola Mundo".swapcase())   # hOLA mUNDO

# title(): primera letra de cada palabra en mayuscula
print("hola mundo".title())   # Hola Mundo

# --- metodos que devuelven booleanos ---
print("hola".endswith("la"))      # True
print("hola".startswith("ho"))    # True
print("hola123".isalnum())        # True  (solo letras y digitos)
print("hola".isalpha())           # True  (solo letras)
print("hola".islower())           # True  (solo minusculas)
print("HOLA".isupper())           # True  (solo mayusculas)
print("   ".isspace())            # True  (solo espacios)