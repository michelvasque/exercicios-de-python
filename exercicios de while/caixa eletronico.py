nota1=0
nota10=0
nota20=0
nota50=0
valor=0

print("=========>   Banco do Vascâo  <==============")

num=int(input("Digite o valor a ser sacado :"))

while True:
 if(valor+50<=num):
   nota50+=1
   valor=valor+50
 elif(valor+20<=num):
  nota20+=1
  valor=valor+20
 elif(valor+10<=num):
  nota10+=1
  valor=valor+10
 elif(valor+1<=num):
    nota1+=1
    valor=valor+1
 else:
    print("-------..--------")
    print("Quantidade de notas disponibilizadas para o valor",num)
    print('nota50=',nota50)    
    print('nota20=',nota20)    
    print('nota10=',nota10)    
    print('nota01=',nota1)    
    break
















