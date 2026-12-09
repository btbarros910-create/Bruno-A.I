valor = int(input('Qual o valor que pretende levantar? '))
if valor < 10 or valor > 400:
    print("Levantamento recusado: O valor deve estar entre 10€ e 400€.")
elif valor % 5 != 0:
    print("Levantamento recusado: O valor deve ser múltiplo de 5€.")
else:
    notas = [200, 100, 50, 20, 10, 5]
    for nota in notas:
        quantidade = valor // nota
        valor = valor % nota
        if quantidade > 0:
            print(f"{quantidade} nota de {nota}€")