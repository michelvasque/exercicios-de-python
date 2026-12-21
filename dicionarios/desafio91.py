import random
from operator import itemgetter
jogo={
 'jogador1':random.randint(1,6),
 'jogador2':random.randint(1,6),
 'jogador3':random.randint(1,6),
 'jogador4':random.randint(1,6),
}
raking={}

# faz o laço para pegar a chave e valor dos dados do dicionario k = chave , c = valor , o .itens() e para percorrer o dicionario 
for k,c in jogo.items():
     print(f"jogador {k} tirou {c} no dado")  
# o dicionario ranking recebe o jogo ordenado (sorted) e usa o key=itemgetter(1) para ordenar pelo valor e não pela chave
raking=sorted(jogo.items(),key=itemgetter(1),reverse=True)
print("o ranking dos vencedores")
print(raking)
for i,v in enumerate(raking):
     print(f"{i+1} lugar: {v[0]} coom {v[1]}")
