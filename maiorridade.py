ano=0
soma=0

for c in range(0,7):
    ano=int(input(f"Digite a {c+1} idade :"))
    if ano<18:
        soma+=1

print (f"A qtd de pessoas que são de menor é {soma}")

