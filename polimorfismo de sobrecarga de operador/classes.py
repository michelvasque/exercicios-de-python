class Carteira:

    def __init__(self,saldo:float|int =0):
        self.__saldo=saldo

    def __str__(self):
     return f"você tem {self.__saldo} na carteira"    

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self,valor):
        raise property("você não tem autorização para mexer nesse valor")    

    #metodo de sobrecarga do operador == para analisar pelo valor que tem na carteira
    def __eq__(self, value):
       if self.__saldo == value.__saldo :
          return True
       else:
          return False   

    def __iadd__(self, other:int|float):
        self.__saldo = self.__saldo+other 
        return self
      