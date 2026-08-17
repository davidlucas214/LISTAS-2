# Questao 4
notas = [7.5, 8.0, 6.0, 9.5, 5.5]
soma = 0

for nota in notas:
    soma = soma + nota

media = soma / len(notas)
print("Media:", round(media, 2))
