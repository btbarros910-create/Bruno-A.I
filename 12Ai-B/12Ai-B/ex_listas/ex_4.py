def media(lista):
    soma = 0

    for valor in lista:
        soma += valor

    return soma / len(lista)


lista = []

n = int(input("Quantos valores pretende inserir? "))

for i in range(n):
    valor = int(input(f"Introduza o {i+1}º valor: "))
    lista.append(valor)

resultado = media(lista)

print("A média dos valores é:", resultado)