# Questao 12
numeros = [2, 5, 2, 8, 5, 9, 2, 8, 10]
nova_lista = []

for numero in numeros:
    if numero not in nova_lista:
        nova_lista.append(numero)

print(nova_lista)
