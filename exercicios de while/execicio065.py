maior=0
c=0
num=0
teste="S"
soma=0
media=0.0
menor
while teste == "S":
  c+=1
  num=int(input("Digite o numero:"))
  teste=str(input("quer continuar S/N").upper())
  soma=soma+num
  m=num
   
if maior >num:
      pass
else:
   maior=num

if menor < num:
      menor=m
else:
   menor=num   
  
media=soma/c

print("A média dos numeros foi ",media)
print("o maior numero foi ", maior)
print("o menor numero foi",menor)