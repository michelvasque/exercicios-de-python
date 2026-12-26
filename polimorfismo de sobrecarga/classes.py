class Analisador:
    from functools import singledispatchmethod

    @singledispatchmethod
    def analisar(self,valor):
        print(f"Não foi possivel analisar o valor")
    @analisar.register
    def _(self , valor:int):
        print(f"{valor} é um numero inteiro")
    @analisar.register
    def _(self,valor:float):    
       print(f"{valor} é um numero float")
    @analisar.register
    def _(self,valor:str):
        print(f"{valor} é uma cadeia de caracteres")   

    @analisar.register
    def _(self,valor:tuple|list|dict):
     print(f"{valor} é uma coleção")     