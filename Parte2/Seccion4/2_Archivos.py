import sys
import errno

# abrir un archivo: open(nombre, modo, encoding)
# modos: 'r' leer, 'w' escribir, 'a' agregar, 'rb' leer binario, etc.

# forma segura de abrir archivos con try-except
try:
    archivo = open("mi_archivo.txt", "r", encoding="utf-8")
    contenido = archivo.read()
    print(contenido)
    archivo.close()   # siempre cerrar el archivo al terminar
except IOError as e:
    print("Error al abrir el archivo:", e)
    print("Codigo de error:", e.errno)

    # codigos de error comunes
    if e.errno == errno.ENOENT:
        print("El archivo no existe")
    elif e.errno == errno.EACCES:
        print("No tienes permiso para abrir el archivo")

# forma recomendada: with (cierra el archivo automaticamente)
try:
    with open("mi_archivo.txt", "r", encoding="utf-8") as archivo:
        contenido = archivo.read()
        print(contenido)
except IOError as e:
    print("Error:", e.errno, e)

# escribir en un archivo
try:
    with open("mi_archivo.txt", "w", encoding="utf-8") as archivo:
        archivo.write("Hola mundo\n")
        archivo.write("Segunda linea\n")
except IOError as e:
    print("Error al escribir:", e)

# agregar contenido sin borrar lo existente
try:
    with open("mi_archivo.txt", "a", encoding="utf-8") as archivo:
        archivo.write("Linea agregada\n")
except IOError as e:
    print("Error:", e)

# streams predefinidos: siempre estan abiertos al iniciar el programa
sys.stdout.write("Esto va a la salida estandar\n")    # igual que print()
sys.stderr.write("Esto va a la salida de errores\n")  # para mensajes de error
entrada = sys.stdin   # flujo de entrada estandar (teclado)