# Questao 13
numeros = []

for i in range(10):
    numero = float(input("Digite um numero: "))
    numeros.append(numero)

soma = 0

for numero in numeros:
    soma = soma + numero

media = soma / len(numeros)

print("Media:", media)
print("Valores acima da media:")

for numero in numeros:
    if numero > media:
        print(numero)
