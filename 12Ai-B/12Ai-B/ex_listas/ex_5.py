lista = []
par = []
impar = []

print("Introduza 20 números inteiros:")

for i in range(20):
    numero = int(input(f"Número {i+1}: "))
    lista.append(numero)

for numero in lista:
    if numero % 2 == 0:
        par.append(numero)
    else:
        impar.append(numero)

print("\nLista original:", lista)
print("Lista PAR:", par)
print("Lista ÍMPAR:", impar)