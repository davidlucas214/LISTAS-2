# Questao 19
produtos = ["Teclado", "Mouse", "Monitor", "Notebook", "Headset"]
quantidades = [12, 25, 4, 3, 8]

produto = input("Digite o produto que deseja consultar: ")
encontrou = False

for i in range(len(produtos)):
    if produtos[i].lower() == produto.lower():
        print("Produto:", produtos[i])
        print("Quantidade:", quantidades[i])

        nova_quantidade = int(input("Digite a nova quantidade: "))
        quantidades[i] = nova_quantidade

        encontrou = True

if not encontrou:
    print("Produto nao encontrado.")

print("Produtos com estoque inferior a 5:")

for i in range(len(produtos)):
    if quantidades[i] < 5:
        print(produtos[i], "-", quantidades[i])

maior = quantidades[0]
produto_maior = produtos[0]

for i in range(len(quantidades)):
    if quantidades[i] > maior:
        maior = quantidades[i]
        produto_maior = produtos[i]

print("Maior estoque:", produto_maior)
print("Quantidade:", maior)
