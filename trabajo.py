import random


def main() -> None:
    numero_secreto = random.randint(1, 21)
    intentos = 0

    print("Adivina el numero secreto del 1 al 21")

    while True:
        entrada = input("Escribe tu numero: ").strip()

        if not entrada.isdigit():
            print("Por favor, ingresa un numero valido.")
            continue

        numero = int(entrada)

        if numero < 1 or numero > 21:
            print("El numero debe estar entre 1 y 21.")
            continue

        intentos += 1

        if numero < numero_secreto:
            print("Muy bajo. Intenta de nuevo.")
        elif numero > numero_secreto:
            print("Muy alto. Intenta de nuevo.")
        else:
            print(f"Correcto. Adivinaste el numero {numero_secreto} en {intentos} intento(s).")
            break


if __name__ == "__main__":
    main()
