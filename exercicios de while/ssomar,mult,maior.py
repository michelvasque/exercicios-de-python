n1=0
n2=0
menu=0

while menu!=5:
    n1=int(input("Digite um numero"))
    n2=int(input("Digite outro numero"))
    print("[1] para somar")
    print("[2] para multiplicar")
    print("[3] para mostrar o maior")
    print("[4] para digitar novos numeros")
    print("[5] para sair")
    menu=int(input("Digite o numero desejado"))

    if(menu==1):
        print(n1+n2)

    if(menu==2):
            print(n1*n2)

    if(menu==3):
            print(f'maior numero é : {max(n1,n2)}')        


print ('-----Fim------')