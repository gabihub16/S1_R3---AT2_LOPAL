#Exercício 3
# Faça um algoritmo que imprima o nome digitado pelo usuário na vertical em escada.

nome = input("Digite seu nome: ")
escada = ""

for letra in nome:
    escada = escada + letra
    print(escada)