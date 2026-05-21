# Exercício 8
# Dada a lista L = [5, 7, 2, 9, 4, 1, 3] Escreva um programa que imprima as seguintes informações: a) tamanho da lista. b)
#  maior valor da lista. c) menor valor da lista. d) soma de todos os elementos da lista. e) lista em ordem crescente. f) 
# lista em ordem decrescente.

L = [5, 7, 2, 9, 4, 1, 3]

print(L)

tamanho = len(L)
print(f"O tamanho da lista é: {tamanho}")


maior = max(L)
menor = min(L)
print(f"O maior número é: {maior}")
print(f"O menor número é: {menor}")

soma = sum(L)
print(f"A soma da lista é: {soma}")

L.sort()
print(f"A lista crescente: {L}")

L.reverse()
print(f"A lista decrescente: {L}")