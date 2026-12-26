from classes import *
def main():
 p=Aluno("Marcelo" , 21,"Cozinheiro","noite")
 print(p.__dict__)
 p.fazer_aniversario()
 #print(p.__dict__)
 print(p.estuda())


 p2 =Professor("Angela",50,"Cozinha","Bacharel")
 print(p2.__dict__)
 p2.fazer_aniversario()
 print(p2.__dict__)
 p2.estuda()
 p2.dar_aula()

if __name__ == "__main__":
    main()