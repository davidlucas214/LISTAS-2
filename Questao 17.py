# Questao 17
numeros = [10, 25, 8, 30, 15, 30, 20]

maior = None
segundo_maior = None

for numero in numeros:
    if maior is None or numero > maior:
        segundo_maior = maior
        maior = numero
    elif numero != maior and (segundo_maior is None or numero > segundo_maior):
        segundo_maior = numero

print("Maior:", maior)
print("Segundo maior:", segundo_maior)
