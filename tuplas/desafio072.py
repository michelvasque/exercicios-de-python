numeros=("zero","um","dois","tres")
n=len(numeros)
print(n)

num=int(input("Digite um número :"))
for cont in range(0,len(numeros)):
  if(num <0 or num >3):
     num=int(input("Digite novamente , apenas entre 0 e 3 :"))
print(numeros[num])