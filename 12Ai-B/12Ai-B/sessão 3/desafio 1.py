#Bruno Barros 12ºA no ambito de AI-B
def calcular_imc(peso, altura):
    # Calcula o IMC
    imc = peso / (altura ** 2)

    # Arredonda a duas casas decimais
    imc_arr = round(imc, 2)

    # Classifica o IMC com condições
    if imc_arr < 18.5:
        categoria = "Baixo peso"
    # Continua com as condições corretas
    elif 18.5 < imc_arr < 25:
        categoria = "Peso normal"
    elif 25 < imc_arr < 30:
        categoria = "Excesso de peso"
    else:
        categoria = "Obesidade"
    return f"IMC: {imc_arr} - {categoria}"

peso = float(input("Indique o seu peso: "))
altura = float(input("Insira sua altura: "))
print(calcular_imc(peso, altura))