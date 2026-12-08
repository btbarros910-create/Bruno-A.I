#Bruno Barros 12ºA no ambito de AI-B

def area_perimetro_retangulo(largura, altura):
    area = largura * altura
    perimetro = 2 * (largura + altura)
    return area, perimetro

largura_usr = float(input("Introduza a largura do retângulo: "))
altura_usr = float(input("Introduza a altura do retângulo: "))


area_resultado, perimetro_resultado = area_perimetro_retangulo(
    largura_usr, altura_usr
)

print("\n--- Resultados ---")
print(f"Área do Retângulo: {area_resultado}")
print(f"Perímetro do Retângulo: {perimetro_resultado}")