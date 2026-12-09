def max_lista(lista):
    if len(lista) == 0:
        return 0

    maior = lista[0]
    i = 1

    while i < len(lista):
        if lista[i] > maior:
            maior = lista[i]
        i += 1

    return maior
print(max_lista([3, 8, 2, 10, 5]))
print(max_lista([]))                