from functools import singledispatchmethod

class Analisador:
    
    @singledispatchmethod
    def analisar(self,valor):
        print("não")

    @analisar.register
    def _(self,valor:int):
        print(f"{valor} é inteiro")

    @analisar.register
    def _(self,valor:str):
        print(f"{valor} é  string"  )  

