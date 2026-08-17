# Questao 9
numeros = []

for i in range(5):
    numero = int(input("Digite um numero: "))
    numeros.append(numero)

print("Lista antes:", numeros)

remover = int(input("Digite o numero que deseja remover: "))

if remover in numeros:
    numeros.remove(remover)
    print("Numero removido.")
else:
    print("Numero nao encontrado.")

print("Lista depois:", numeros)
