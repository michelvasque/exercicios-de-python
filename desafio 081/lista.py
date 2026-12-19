
lista=[]
continuar="s"
tot=0
lista5=[]
cont=0
while True:
  lista.append(int(input("Digite o numero")))
  continuar=input("Deseja continuar ? s/n")

  if(continuar=="s"):
    pass
  else:

    print("A quantidade de numeros digitados foi ",len(lista))
    print('A ordem decrescente é :',sorted(lista,reverse=True))
    if 5 in lista:
     primeiro=(lista.index(5))  
     segundo=(lista.index())       
     print(f'Tem 5 na lista , nas posições {lista5}')
    break