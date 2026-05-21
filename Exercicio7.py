# Exercício 7
# Faça um algoritmo utilizando o laço FOR que descreva o Fatorial de um número digitado pelo usuário.

n = int(input("Digite um número: "))

fatorial = 1

print(f"{n}! = ", end="")

for i in range(n, 0, -1):
    fatorial = fatorial * i
    print(i, end="")
    if i > 1:
        print(" x ", end="")

print(f" = {fatorial}")