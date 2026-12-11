from ContaBancaria import *

def main():

 c1=ContaBancaria(1,"Marcelo",2000,"123456")
 print(c1.__dict__)
 #c1.validar_senha=123
 #c1.sacar(1000)
 c1.nome="michel"
 #c1.depositar=-500
 
 
 
if __name__=="__main__":
 main() 