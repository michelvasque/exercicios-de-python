from polimorfismo import *
def main():

 m=mae("Angela")
 fa=filha("Marcela")
 fo=filho("Michel")

 ''' polimorfismo onde a classe filha sobreescreve um metodo da classe mãe ''' 

 m.fritar_coxinha()
 m.fazer_pudim()
 '''aqui a classe filha sobreescreve a classe mae no metodo fritar coxinha'''
 fa.fazer_pudim()
 fa.fritar_coxinha()
 '''aqui a classe filho sobreescreve a classe mae no metodo fazer pudimv'''
 fo.fritar_coxinha()
 fo.fazer_pudim()


if __name__ =="__main__":
  main()   