# Questao 18
numeros = [2, 3, 2, 5, 3, 2]
vistos = []

for numero in numeros:
    if numero not in vistos:
        quantidade = 0

        for valor in numeros:
            if valor == numero:
                quantidade = quantidade + 1

        print(numero, "aparece", quantidade, "vezes")
        vistos.append(numero)
