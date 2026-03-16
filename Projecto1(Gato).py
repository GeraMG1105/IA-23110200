from random import randrange


def mostrar_tablero(tablero):
    print("+-------" * 3 + "+")
    for fila in range(3):
        print("|       " * 3 + "|")
        for col in range(3):
            print("|   " + str(tablero[fila][col]) + "   ", end="")
        print("|")
        print("|       " * 3 + "|")
        print("+-------" * 3 + "+")


def pedir_movimiento(tablero):
    while True:
        movimiento = input("Ingresa tu movimiento: ")
        if not (len(movimiento) == 1 and '1' <= movimiento <= '9'):
            print("Movimiento invalido, intentalo de nuevo!")
            continue
        mov = int(movimiento) - 1
        fila, col = mov // 3, mov % 3
        if tablero[fila][col] in ['O', 'X']:
            print("Ese lugar ya esta ocupado, elige otro!")
            continue
        tablero[fila][col] = 'O'
        break


def casillas_libres(tablero):
    return [(f, c) for f in range(3) for c in range(3) if tablero[f][c] not in ['O', 'X']]


def hay_ganador(tablero, signo):
    quien = 'yo' if signo == 'X' else 'tu'
    diag1 = diag2 = True
    for i in range(3):
        if tablero[i] == [signo] * 3:          # fila
            return quien
        if all(tablero[f][i] == signo for f in range(3)):  # columna
            return quien
        if tablero[i][i] != signo:
            diag1 = False
        if tablero[2-i][2-i] != signo:
            diag2 = False
    if diag1 or diag2:
        return quien
    return None


def turno_maquina(tablero):
    libres = casillas_libres(tablero)
    if libres:
        fila, col = libres[randrange(len(libres))]
        tablero[fila][col] = 'X'


tablero = [[3*f + c + 1 for c in range(3)] for f in range(3)]
tablero[1][1] = 'X'
turno_humano = True

while casillas_libres(tablero):
    mostrar_tablero(tablero)
    if turno_humano:
        pedir_movimiento(tablero)
        ganador = hay_ganador(tablero, 'O')
    else:
        turno_maquina(tablero)
        ganador = hay_ganador(tablero, 'X')
    if ganador:
        break
    turno_humano = not turno_humano

mostrar_tablero(tablero)
if ganador == 'tu':
    print("Ganaste!")
elif ganador == 'yo':
    print("Gane yo!")
else:
    print("Empate!")