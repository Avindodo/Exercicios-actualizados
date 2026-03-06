#!/usr/bin/env python3

import os

os.system("clear")



#1- Desenvolve um Programa em python para efectuar a troca de duas variaves A e B de tal forma que , B contem o valor de A e A       contem o valor de B.
#2- Desenvolve um programa para ler um numero e mostrar a tela o seu antecessor e sucessor
#3- Desenvolve um programa para ler dois numeros inteiro e mostrar na tela o produto,a soma , a diferenca , a divisao e o resto da divisao

def troca():
    os.system("\techo Troca de Duas Variaveis\n")
    A = input("Digite o valor da Variável A: ")
    B = input("Digite o valor da Variável B: ")

    A, B = B, A

    print(f"\nDepois da troca: A = {A}  B = {B}\n")


def antecessor_sucessor():
    
    os.system("\techo calculo do Antecessor e sucessor de um numero\n")
    num = int(input("Digite um número: "))

    print(f"\nAntecessor: {num-1}")
    print(f"Sucessor: {num+1}\n")


def calculadora():

    num1 = int(input("Digite um número inteiro: "))
    num2 = int(input("Digite outro número inteiro: "))

    print(f"\n{num1} + {num2} = {num1 + num2}")
    print(f"{num1} * {num2} = {num1 * num2}")
    print(f"{num1} - {num2} = {num1 - num2}")

    if num2 != 0:
        print(f"{num1} / {num2} = {num1 / num2}")
        print(f"{num1} % {num2} = {num1 % num2}")
    else:
        print("Divisão por zero não é permitida.")

    print()


def main():

    troca()
    antecessor_sucessor()
    calculadora()


main()
