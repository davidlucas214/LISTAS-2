# Questao 7
numeros = []

for i in range(8):
    numero = int(input("Digite um numero: "))
    numeros.append(numero)

pesquisa = int(input("Digite o numero que deseja pesquisar: "))
encontrou = False

for numero in numeros:
    if numero == pesquisa:
        encontrou = True

if encontrou:
    print("O numero esta na lista.")
else:
    print("O numero nao esta na lista.")
