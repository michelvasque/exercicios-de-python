pessoas={'nome':'Michel','idade':'30','sexo':'M'}

# print (f"{pessoas["nome"]} tem {pessoas["idade"]} anos e o sexo {pessoas["sexo"]}")
print(pessoas.values())
print(pessoas.items())

for k,v in pessoas.items():
    print( f"{k} = {v}")