# Questao 20
vendas = [1250, 980, 1430, 2100, 1750, 890, 1620]

soma = 0

for venda in vendas:
    soma = soma + venda

media = soma / len(vendas)

maior = vendas[0]
menor = vendas[0]

for venda in vendas:
    if venda > maior:
        maior = venda
    if venda < menor:
        menor = venda

dias_acima = 0

for venda in vendas:
    if venda > media:
        dias_acima = dias_acima + 1

percentual = (dias_acima / len(vendas)) * 100

print("Total vendido:", soma)
print("Media diaria:", round(media, 2))
print("Maior venda:", maior)
print("Menor venda:", menor)
print("Dias acima da media:", dias_acima)
print("Percentual acima da media:", round(percentual, 2), "%")
