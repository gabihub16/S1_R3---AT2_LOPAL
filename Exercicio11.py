# Exercício 11
# Escreva um programa que peça um número de 1 a 10, e mostre a tabuada desse número.

n = int(input("Digite um número de 1 a 10: "))

print(f"Tabuada do {n}")

for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")