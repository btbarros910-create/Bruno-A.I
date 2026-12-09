lista = []

n = int(input("Quantos números deseja inserir? "))

for i in range(n):
    valor = int(input(f"Introduza o {i+1}º número: "))
    lista.append(valor)

repetidos = []

for numero in lista:
    if lista.count(numero) > 1 and numero not in repetidos:
        repetidos.append(numero)

if len(repetidos) == 0:
    print("Não existem números repetidos na lista.")
else:
    print("Números repetidos:", repetidos)