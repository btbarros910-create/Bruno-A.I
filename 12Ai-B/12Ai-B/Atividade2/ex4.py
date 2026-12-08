import random

n= random.randint(1,100)
tentativas = 0
palpites = -1
print("Tenta adivinhar o numero entre 0 e 100")
while palpites != n:
    palpites = int(input("Insira um numero entre 0 e 100: "))
    tentativas += 1

    if palpites < n:
        print("Mais alto")
    elif palpites > n:
        print("Mais baixo")
    else:
        print(f"Acertou, precisaste {tentativas} tentativas")


