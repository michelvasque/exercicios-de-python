num=0
soma=0
c=0
guarda=[]
while num != 999 :
    c+=1
    num=int(input('Digite o numero'))
    guarda.append(num)
    if(num==999):
        pass
    else:
        soma=soma+num

print(f'a soma dos numeros digitados foi = {soma} desconsiderando o 999, e a quantidade numeros digitados foi : {c}')  
print(f' os  numeros digitados foram{guarda}')  