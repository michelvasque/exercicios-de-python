from Credencial import *

def main():

 
 c1=Credencial()
 c1.senha='a'
 print(c1.__dict__)
 print(c1.senha)
 c1.validar("ab")

if __name__=="__main__":
   main()     