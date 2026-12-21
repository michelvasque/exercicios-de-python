class Carteira:
    def __init__(self,saldo:int|float=0):
        self.__saldo=saldo

    def __str__(self):
        return f"voce tem R${self.__saldo} na carteira"    
    
    #metodo magico de sobrecarga de operado eq = ==
    def __eq__(self, value):
        if self.__saldo==value:
         return True
        else:
         return False  

    def __le__(self, other):
       if self.__saldo <= other.__saldo:
          return True
       else:
          return False  

    def __iadd__(self, other):
       self.__saldo=self.__saldo+other
       return self     

    @property
    def saldo(self,valor):
        return self.__saldo    

    @saldo.setter
    def saldo(self,valor):
        print("erro")