# Questao 16
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

soma_total = 0

for linha in matriz:
    soma_linha = 0

    for numero in linha:
        print(numero, end=" ")
        soma_total = soma_total + numero
        soma_linha = soma_linha + numero

    print()
    print("Soma da linha:", soma_linha)

print("Soma total:", soma_total)
