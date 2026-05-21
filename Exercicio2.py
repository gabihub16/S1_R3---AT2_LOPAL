# Exercício 2
# Escreva um script que leia três números e mostre o maior e o menor deles. Use Lista.

n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digita o segundo número: "))
n3 = int(input("Digita o terceiro número: "))

listagem = [n1, n2, n3]
listagem.sort()

print(listagem)
maior = listagem[2]
menor = listagem[0]

print(f"O maior número é {maior}")
print(f"O menor número é {menor}")