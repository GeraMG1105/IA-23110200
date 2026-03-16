# hay dos tipos de errores en Python:

# 1. SyntaxError: error al escribir el codigo (antes de ejecutar)
# print("Hola, mundo!)   # falta la comilla de cierre -> SyntaxError

# 2. Exceptions: errores durante la ejecucion
# print(1/0)   # ZeroDivisionError

# try-except: captura errores para que el programa no se detenga
while True:
    try:
        numero = int(input("Ingresa un numero entero: "))
        print(numero / 2)
        break
    except:
        print("Valor invalido, intentalo de nuevo...")

# multiples except: captura diferentes tipos de error por separado
while True:
    try:
        numero = int(input("Ingresa un numero entero: "))
        print(5 / numero)
        break
    except ValueError:
        print("Eso no es un numero valido.")
    except ZeroDivisionError:
        print("No se puede dividir entre cero.")
    except:
        print("Ocurrio un error inesperado.")   # siempre al final

# tambien puedes agrupar excepciones en un solo except
while True:
    try:
        numero = int(input("Ingresa un numero entero: "))
        print(5 / numero)
        break
    except (ValueError, ZeroDivisionError):
        print("Valor incorrecto o division entre cero.")
    except:
        print("Ocurrio un error inesperado.")

# excepciones comunes en Python:
# ZeroDivisionError  -> division entre cero
# ValueError         -> valor incorrecto (ej: int("hola"))
# TypeError          -> tipo de dato incorrecto
# AttributeError     -> atributo que no existe
# SyntaxError        -> error de escritura en el codigo
# KeyboardInterrupt  -> el usuario presiono CTRL+C