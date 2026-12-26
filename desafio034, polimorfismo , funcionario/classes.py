from abc import ABC , abstractmethod
from functools import singledispatchmethod
class Funcionario(ABC):
    def __init__(self,nome:str="",salario:float=1600):
        self.nome=nome
        self.__salario=salario

    @abstractmethod
    def calcular_bonus():
        pass


    @property
    def salario(self):
        return self.__salario

    @salario.setter
    def salario(self,valor:float):
         if(self.__salario>valor):
                raise ValueError("Salario não pode ser menor ")
         else:    
                  self.__salario=valor
                  

    def __str__(self):
     return(f"O funcionario {self.nome} é {self.__class__.__name__} e tem um bônus no salário de {self.calcular_bonus()} e ficou com o sala´rio de {self.__salario + self.calcular_bonus()}")    
                  
        


class Gerente(Funcionario):
    
    

    def calcular_bonus(self):
      print(self.salario)  
      return (self.salario*0.15)



class Desenvolvedor(Funcionario):
    
    

    def calcular_bonus(self):
      print(self.salario)  
      return (self.salario*0.08)    


    
    
    
            


        