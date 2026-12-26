from abc import ABC,abstractmethod
import re
class Validador(ABC):

    @abstractmethod
    def validar(self):
        pass


class Usuario(Validador):
 def validar(self,valor:str)->bool:
        regex=r"^[a-z0-9_]{5,20}"
        if re.fullmatch(regex,valor):
            return True
        else :
            return False


class Email(Validador):
 def validar(self):
        pass


class Senha(Validador):
  def validar(self):
         pass
  

def validar_dado(validador,valor):
    resultado=validador.validar(valor)  
    print(f"valor: {valor} é valido {'Sim' if resultado else 'Nao'}" )