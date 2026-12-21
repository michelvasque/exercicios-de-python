nome=""
preco=0.0
continuar="s"
total=0
maiores=0
menor=""
menor2=999999.9

while True:
    nome=str(input("Digite o nome do produto :"))
    preco=float(input("Digite no preço do produto:"))
    total=total+preco
    
    if(preco>1000):
       maiores+=1

    if(menor2>preco):
       menor2=preco
       menor=nome
    
    continuar=str(input("Deseja continuar :"))
    if(continuar=="s"):
     print('----------------------')
     
    else:
       print("Total gasto foi de :",total)
       print("Total de produtos que custam mais de 1000 foi de :",maiores)
       print(f"O produto com o menor preço foi {menor} com o preço {menor2}")
       break
