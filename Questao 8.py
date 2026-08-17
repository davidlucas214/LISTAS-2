# Questao 8
nomes = ["Ana", "Bruno", "Carlos", "Daniel", "Eduarda"]
nome = input("Digite um nome: ")
encontrou = False

for i in range(len(nomes)):
    if nomes[i] == nome:
        print("Posicao:", i)
        encontrou = True

if not encontrou:
    print("Nome nao encontrado.")
