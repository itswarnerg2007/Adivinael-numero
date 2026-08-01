import random

print("Hello, World!")
print("Bienvenido al juego de adivinar el número.")
print("Piensa en un número entre 1 y 100, y yo intentaré adivinarlo.")

# Genera un número aleatorio entre 1 y 100
numero_secreto = random.randint(1, 100)
intentos = 0

while True:
    intento = int(input("Introduce tu intento: "))
    intentos += 1

    if intento < numero_secreto:
        print("Demasiado bajo, intenta de nuevo")
    elif intento > numero_secreto:
        print("Demasiado alto, intenta de nuevo")
    else:
        print(f"¡Felicidades! Adivinaste el número {numero_secreto} en {intentos} intentos.")
        break
