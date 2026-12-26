from abc import ABC,abstractmethod

class funcionario(ABC):
    def __init__ (self,nome:str=None,salario:float=1620):
        self.nome=nome 
        self.___salario=salario 

    @abstractmethod
    def calcular_bonus(self):
            pass    
        

    @property
    def salario(self):
        return self.___salario

    @salario.setter
    def salario(self,valor:float=None):
        if(valor<self.___salario):
            raise ValueError("Não pode reduzir o salário")
        if(valor>=self.___salario):
            self.___salario=valor
        if(valor==None):
            raise ValueError("Não pode valor nulo , preencha algum valor")   

    def __str__(self):
        return f"{self.nome} ganha {self.salario} e o bonus é de {self.calcular_bonus()}"



    
class desenvolvedor(funcionario):
     

     def calcular_bonus(self):
        return self.salario*0.10    

class designer(funcionario):
     def calcular_bonus(self):
         return self.salario*0.08

class gerente(funcionario):
    def __init__(self):
        pass

    def calcular_bonus(self):
        return (self.salario*0.15)
            