lista = []

n = int(input("Quantos elementos terá a lista? "))

for i in range(n):
    valor = int(input(f"Introduza o {i+1}º valor: "))
    lista.append(valor)

# Ordenação sem usar sort()
for i in range(len(lista)):
    for j in range(len(lista) - 1 - i):
        if lista[j] > lista[j + 1]:
            lista[j], lista[j + 1] = lista[j + 1], lista[j]

print("Lista ordenada:", lista)