def max_lista(lista):
    if not lista:
        return 0

    # Inicialize o maior valor e use o ciclo FOR para o encontrar
    maior = lista[0]
    for n in lista:
        if n > maior:
            maior = n

    return maior


# Testando a sua função
valores = [10, 20, 99, 40]
print(f"max_lista([10, 20, 99, 40])-> {max_lista(valores)}")
valores = []
print(f"max_lista([])-> {max_lista(valores)}")