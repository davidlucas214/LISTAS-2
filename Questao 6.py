# Questao 6
numeros = [2, 7, 10, 15, 18, 21, 24, 31, 40, 43]
pares = 0
impares = 0

for numero in numeros:
    if numero % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print("Pares:", pares)
print("Impares:", impares)
