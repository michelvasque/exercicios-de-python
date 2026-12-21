def tamanho(*tam):
  
   cont=0

   while cont < len(tam):
      txt=tam[cont]
      print("-"*len(txt))
      print(f"{tam[cont]}") 
      cont+=1

   



texto=str(input("Escreva algo :"))
tamanho(texto)
