# Exercício 4
# A série de Fibonacci é formada pela seqüência 1,1,2,3,5,8,13,21,34,55,... (o próximo termo, a partir do terceiro (número 2),
#  é sempre gerado a partir do somatório dos últimos dois). Faça um programa capaz de gerar a série até o n−ésimo termo
#  (onde o valor n deve ser inserido pelo usuário).

n = int(input("Até qual digito você quer a série de Fibonacci? "))
a, b = 1, 1

sequencia = []
if n <= 0:
    print("0 não é possivel...")
elif n == 1:
    print("série de Fibonacci até o 1º digito:" [1])
else:
    count = 0
    while count < n:
        sequencia.append(a)
        a, b = b, a + b
        count += 1
    print(f"Série de Fibonacci até o {n}º digito:")
    print(sequencia)