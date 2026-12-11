from ContaBancaria import *

def main():

 c1=ContaBancaria(1,"Marcelo",2000,123)
 #c1.validar_senha=123
 #c1.sacar=10000
 #c1.depositar=-500
 
 c1.validar_senha=int(input("Digite a senha"))
 while c1.validar_senha==False:
    c1.validar_senha=int(input("Digite a senha"))
 
if __name__=="__main__":
 main() 