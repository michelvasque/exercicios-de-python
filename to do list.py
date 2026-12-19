lista=[]

while True:
    
    
    lista.append(str(input("Digite a tarefa ou digite ")))
    c=int(input("Digite 0 para finalizar ou 1 para excluir ou 2 para continua"))
    if(c==0):
        print("Programa finalizado")
        break
    if(c==1):
       excluir=int(input("Digite o númeroda tarefa que deseja excluir"))
       print(excluir)
       del lista[excluir]
       print(lista)
    else:
     w=0
     for t in lista:
      
      print(f"Tarefa{w}:{t}")
      w+=1