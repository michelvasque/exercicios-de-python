import random

computador=random.randint(0,10)
jogador=0
vitoria=0
soma=0
modo="A"
while True:
    jogador=int(input("Escolha um numero de 0 a 10:"))
    print("----------")
    modo=input("Quer Par ou Impar  P/I:")
    print("----------")
    soma=jogador+computador
    if(modo=="P"):    
        if(soma%2==0):
            print(f"você escolheu :{jogador} e computador escolheu :{computador}")
            print("Você ganhou , congratulations")
            vitoria+=1
        else:
            print(f"você escolheu :{jogador} e computador escolheu :{computador}")
            print("You lose!!")
            print("seu total de vitori foi",vitoria)
            break    

    if(modo=="I"):    
            if(soma%3==0):
                print(f"você escolheu :{jogador} e computador escolheu :{computador}")
                print("Você ganhou , congratulations")
                vitoria+=1
            else:
                print(f"você escolheu :{jogador} e computador escolheu :{computador}")
                print("You lose!!")
                print("seu total de vitori foi",vitoria)
                break        