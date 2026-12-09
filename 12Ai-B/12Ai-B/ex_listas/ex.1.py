def max_lista (lista)

    if len(lista) == 0:
        return 0
    maior = lista[0]
    for valor in lista:
        if valor > maior:
            maior = valor

    return maior
