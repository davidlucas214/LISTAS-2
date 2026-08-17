# Questao 5
numeros = [15, 8, 23, 4, 42, 10]
maior = numeros[0]
menor = numeros[0]

for numero in numeros:
    if numero > maior:
        maior = numero
    if numero < menor:
        menor = numero

print("Maior:", maior)
print("Menor:", menor)
