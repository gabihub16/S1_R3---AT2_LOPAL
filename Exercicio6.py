# Exercício 6
# Faça um programa que peça um número inteiro e determine se ele é ou não um número primo. Um número primo é aquele que é 
# divisível somente por ele mesmo e por 1. Dica: Utilize o operador aritmético %, que retorna o resto da divisão de dois números.

n = int(input("Digite um número: "))
div = 0

for i in range(1, n + 1):
    if n % i == 0:
        div += 1
if div == 2:
    print(f" {n} é primo")
else:
    print(f" {n} não é primo")