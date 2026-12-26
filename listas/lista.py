valores=[]

for cont in range(0,5):
    valores.append(int(input("Digite o valor")))

for c,v in enumerate(valores):
    print(f"posição {c}")
    print(f"valor {v}")