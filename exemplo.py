#!/usr/bin/env python3

import os
import sys
import time


def limpar():
    os.system("clear")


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

        op = int(input("Escolha uma opcao: "))

        if op == 1:
            os.system("date")
            pausa()

        elif op == 2:
            os.system("whoami")
            pausa()

        elif op == 3:
            os.system("pwd")
            pausa()

        elif op == 4:
            os.system("ls")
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


main()
