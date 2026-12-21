lista=[]
listapares=[]
listaimpares=[]
continuar="s"
cont=0


while True :
    lista.append(int(input("Digite um numero")))
    continuar=str(input("Quer continuar s/n"))
   
    if(continuar != "s"):
      for n in lista:
        if(n%2==0):
           listapares.append(n)
           cont+=1
        elif(n%2!=0):
           listaimpares.append(n)
           cont+=1  
      print(f" os números da lista são :{lista}")
      print(f"Os pares são :{listapares}")
      print(f"os impares são :{listaimpares}")  
      break        