sexo=""
idade=0
continuar="S"
maior=0
homens=0
mulheres=0
menor=0
while True:
    sexo=str(input("Sexo , M/F").upper())
    idade=int(input("Digite a idade:"))
    if(idade>=18):
     maior+=1
     
    if(sexo=="M"):
        homens+=1

    if(sexo=="F" and idade<20):
       mulheres+=1    
    continuar=str(input("Deseja continuar:"))
    if(continuar == "S"):
     print("---------------------------")
    else:
       print("A quantidade de pessoas que tem maiis de 18 anos é :", maior)
       print("Quantidade de homens digitados foi :",homens)
       print("Quantidade de mulheres menores de 20 anos é :",mulheres)
       break   