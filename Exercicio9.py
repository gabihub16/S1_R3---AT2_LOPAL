# Exercício 9
# Dada a tabela em anexo , crie um dicionário que a represente A tabela esta anexada como imagem aqui na atividade

print("Tabela de Preços")

tabela = {
    "produtos": ["Salgado", "Lanche", "Suco", "Refrigerante", "Doce"],
    "precos": ["R$ 4,50", "R$ 6,50", "R$ 3,00", "R$ 3,50", "R$ 1,00"]
}
produtos = tabela["produtos"]
precos = tabela["precos"]

tabelaFinal = list(zip(produtos, precos))

for produto, preco in tabelaFinal:
    print(f"{produto:<15} -> {preco}")