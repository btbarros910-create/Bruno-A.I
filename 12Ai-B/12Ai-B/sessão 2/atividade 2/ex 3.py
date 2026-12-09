frase = input("Introduza uma palavra ou frase: ")
a_contador = 0
e_contador = 0
i_contador = 0
o_contador = 0
u_contador = 0
for letra in frase.lower():
    if letra == 'a':
        a_contador += 1
    elif letra == 'e':
        e_contador += 1
    elif letra == 'i':
        i_contador += 1
    elif letra == 'o':
        o_contador += 1
    elif letra == 'u':
        u_contador += 1
print(f"A - {a_contador}; E - {e_contador}; I - {i_contador}; O - {o_contador}; U - {u_contador}")


