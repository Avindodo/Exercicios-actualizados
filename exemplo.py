#!/usr/bin/env python3

import subprocess
import sys
import time


def limpar():
    subprocess.run(["clear"])


def pausa():
    time.sleep(3)
    limpar()


def menu():

    while True:

        print("\n===== MENU =====")
        print("1- Mostrar data do sistema")
        print("2- Mostrar usuario actual")
        print("3- Mostrar directorio actual")
        print("4- Listar Arquivos")
        print("5- Sair")

        try:
            op = int(input("Escolha uma opcao: "))
        except ValueError:
            print("Digite um numero valido")
            pausa()
            continue

        if op == 1:
            subprocess.run(["date"])
            pausa()

        elif op == 2:
            subprocess.run(["whoami"])
            pausa()

        elif op == 3:
            subprocess.run(["pwd"])
            pausa()

        elif op == 4:
            subprocess.run(["ls", "-1"])
            pausa()

        elif op == 5:
            print("Saindo...")
            time.sleep(2)
            sys.exit()

        else:
            print("ERRO: Opcao invalida")
            pausa()


def main():
    limpar()
    menu()


if __name__ == "__main__":
    main()
