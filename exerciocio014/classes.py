from functools import singledispatchmethod

class Analisador:
    # polimorfismo de sobrecarga
    #varios metodos com mesmo nome
    #analisam o tipo de dado de entrada , se é int ou float ou str
    @singledispatchmethod
    def analisar(self,valor):
        print("vazio")

    @analisar.register
    def _(self,valor:int):
        print(f"{valor} é inteiro")

    @analisar.register
    def _(self,valor:str):
        print(f"{valor} é  string"  )  


    @analisar.register
    def _(self,valor:float):
     print(f"{valor} é  um float"  )        



