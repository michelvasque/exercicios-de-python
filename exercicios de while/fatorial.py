num=int(input("Digite um numero :"))
tot=num
total=1
c=num
while c != 1:
     c-=1
     if(c==num):
         pass
     else:
          tot= tot*c
          print(c)
          print(tot)
             
     
print(f"Fatorial de {num} é  :{tot}")    