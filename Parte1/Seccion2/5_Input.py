# print() muestra datos en consola, input() los recibe del usuario
nombre = input("Ingresa tu nombre: ")
print("Hola, " + nombre + ". Mucho gusto!")

# input() detiene el programa hasta que el usuario presiona Enter
# el parametro opcional es el mensaje que se muestra al usuario
edad = input("Ingresa tu edad: ")
print("Tienes " + edad + " años")

# input() se puede usar para pausar el programa hasta que el usuario decida continuar
print("\nPresiona Enter para terminar el programa.")
input()
print("FIN.")

# IMPORTANTE: input() siempre devuelve un string
# si sumas dos numeros ingresados, los concatena en vez de sumarlos
num1 = input("Ingresa el primer numero: ")   # ejemplo: 12
num2 = input("Ingresa el segundo numero: ")  # ejemplo: 21
print(num1 + num2)   # devuelve "1221", no 33

# para sumarlos como numeros hay que convertirlos con int() o float()
print(int(num1) + int(num2))   # ahora si devuelve 33

# los strings tambien se pueden multiplicar (replicar)
texto = input("Ingresa algo: ")   # ejemplo: hola
print(texto * 3)   # devuelve: holaholahola