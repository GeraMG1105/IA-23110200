# comparar strings con otros strings (compara por codepoint)
print("abc" == "abc")   # True
print("abc" < "abd")    # True  (c tiene menor codepoint que d)
print("B" > "A")        # True

# comparar string con numero
print("hola" == 1)      # False (siempre False)
print("hola" != 1)      # True  (siempre True)
# print("hola" >= 1)    # TypeError: no se pueden comparar

# sorted(): crea una nueva lista ordenada (no modifica la original)
nombres = ["Carlos", "Ana", "Luis", "Beto"]
nueva = sorted(nombres)
print(nueva)     # ['Ana', 'Beto', 'Carlos', 'Luis']
print(nombres)   # ['Carlos', 'Ana', 'Luis', 'Beto'] (sin cambios)

# sort(): ordena la lista en su lugar (modifica la original)
nombres.sort()
print(nombres)   # ['Ana', 'Beto', 'Carlos', 'Luis']

# str(): convierte un numero a string
numero = 42
texto = str(numero)
print(texto, type(texto))   # "42" <class 'str'>
print(str(3.14))            # "3.14"

# int() y float(): convierten string a numero
print(int("42"))       # 42
print(float("3.14"))   # 3.14
print(int("-10"))      # -10

# la conversion falla si el string no es un numero valido
try:
    print(int("hola"))    # ValueError
except ValueError:
    print("No se puede convertir 'hola' a entero")

try:
    print(float("12px"))  # ValueError
except ValueError:
    print("No se puede convertir '12px' a flotante")

digits = [ '1111110',  	# 0
	   '0110000',	# 1
	   '1101101',	# 2
	   '1111001',	# 3
	   '0110011',	# 4
	   '1011011',	# 5
	   '1011111',	# 6
	   '1110000',	# 7
	   '1111111',	# 8
	   '1111011',	# 9
	   ]


def print_number(num):
	global digits
	digs = str(num)
	lines = [ '' for lin in range(5) ]
	for d in digs:
		segs = [ [' ',' ',' '] for lin in range(5) ]
		ptrn = digits[ord(d) - ord('0')]
		if ptrn[0] == '1':
			segs[0][0] = segs[0][1] = segs[0][2] = '#'
		if ptrn[1] == '1':
			segs[0][2] = segs[1][2] = segs[2][2] = '#'
		if ptrn[2] == '1':
			segs[2][2] = segs[3][2] = segs[4][2] = '#'
		if ptrn[3] == '1':
			segs[4][0] = segs[4][1] = segs[4][2] = '#'
		if ptrn[4] == '1':
			segs[2][0] = segs[3][0] = segs[4][0] = '#'
		if ptrn[5] == '1':
			segs[0][0] = segs[1][0] = segs[2][0] = '#'
		if ptrn[6] == '1':
			segs[2][0] = segs[2][1] = segs[2][2] = '#'
		for lin in range(5):
			lines[lin] += ''.join(segs[lin]) + ' '
	for lin in lines:
		print(lin)


print_number(int(input("Enter the number you wish to display: ")))
    