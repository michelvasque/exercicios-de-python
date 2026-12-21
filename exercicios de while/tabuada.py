num=0
cont=0
while True :
    cont=0
    num=int(input("digite o numero das tabuada"))
    if(num<0):
        print ("Numero negativo digitado")
        break
    else:
        while cont!=10:
            cont+=1
            print(f"o numero {num} vezes {cont} é = {num*cont}")
