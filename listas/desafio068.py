valore=[]
posicao=[]

for c in range(0,5):
    valore.append(int(input('Digite o valor')))

for v,p in enumerate(valore):
    if(max(valore)):
     posicao.append(v)

        


print(f"o maior numero digitado foi: {max(valore)} na posição: {valore.index(max(valore))} na posição {posicao}" )
print(f"o min numero digitado foi: {min(valore)} na posição: {valore.index(min(valore))}")    