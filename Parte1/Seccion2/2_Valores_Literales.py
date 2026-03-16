# Literales son valores fijos escritos directamente en el codigo
123        # numero
"soy un literal"  # string

# Sistemas numericos: binario (base 2), octal (base 8), hexadecimal (base 16)
print(0b1010)   # binario  -> 10 en decimal
print(0o17)     # octal    -> 15 en decimal
print(0xFF)     # hex      -> 255 en decimal

# Enteros: numeros sin parte decimal
entero_positivo = 256
entero_negativo = -1
print(entero_positivo, entero_negativo)

# Flotantes: numeros con parte decimal
flotante = 1.27
print(flotante)

# Para usar apostrofes o comillas dentro de un string
print("I'm happy.")               # apostrofe dentro de comillas dobles
print('He said "Python"')         # comillas dentro de comillas simples
print('I\'m happy.')              # apostrofe con caracter de escape

# Booleanos: solo dos valores posibles, True o False
verdadero = True   # equivale a 1
falso = False      # equivale a 0
print(verdadero, falso)
print(int(verdadero), int(falso))  # muestra 1 y 0