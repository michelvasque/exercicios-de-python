from classes import *

def main():

  g=Gerente("Marcelo", 4000)
  g.salario=5000
  print(g)

  d=Desenvolvedor("Michel",5000)
  d.salario=6000
  print(d)

if __name__=="__main__":
    main()    