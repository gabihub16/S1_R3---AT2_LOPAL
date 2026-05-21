# Exercício 5
# Faça um programa que leia e valide as seguintes informações:
# Nome: maior que 3 caracteres;
# Idade: entre 0 e 150;
# Salário: maior que zero;
# Sexo: 'f' ou 'm';
# Estado Civil: 's', 'c', 'v', 'd';

nome = input("Digite seu nome: ")


while len(nome) <= 3:
    nome = input("Seu nome é curto, escreva denovo: ")


idade = int(input("Digite sua idade: "))
while idade < 0 or idade > 150:
    idade = int(input("Sua idade está acima ou abaixo do esperado, digite novamente a sua idade: "))

salario = float(input("Digite seu salário: "))
while salario <= 0:
    salario = float(input("Seu salário não será validado, tente novamente: "))


sexo = input("Escreva seu sexo, (por ex: 'f' para feminino, 'm' para masculino): ").lower()
while sexo != "f" and sexo != "m":
    sexo = input("Escreva seu sexo novamente, (por ex: 'f' para feminino, 'm' para masculino): ").lower()


estadoCivil = input("Escreva seu estado civil (por ex: 's' de solteiro, 'c' de casado, 'v' de viuvo, 'd' de divorciado):").lower()
while estadoCivil != "s" and estadoCivil != "c" and estadoCivil != "v" and estadoCivil != "d":
    estadoCivil = input("Escreva seu estado civil novamente (por ex: 's' de solteiro, 'c' de casado, 'v' de viuvo, 'd' de divorciado").lower()

print("verifique se está certo (caso não esteja certo as suas informações, refaça o seu cadastro):")
print(f"Seu nome: {nome}")
print(f"Sua idade: {idade}")
print(f"Seu salário: {salario}")
print(f"Seu sexo: {sexo}")
print(f"Seu estado civil: {estadoCivil}")