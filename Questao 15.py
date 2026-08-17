# Questao 15
nomes = ["Ana", "Bruno", "Carlos", "Daniel", "Eduarda"]
notas = [8.0, 5.5, 7.0, 4.5, 9.0]

for i in range(len(nomes)):
    if notas[i] >= 6:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

    print(nomes[i], "-", notas[i], "-", situacao)
