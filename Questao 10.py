# Questao 10
numeros = [18, 5, 12, 3, 20, 7, 9]

print("Lista original:", numeros)

crescente = sorted(numeros)
decrescente = sorted(numeros, reverse=True)

print("Crescente:", crescente)
print("Decrescente:", decrescente)

# sort() altera a propria lista.
# sorted() cria uma nova lista ordenada.
