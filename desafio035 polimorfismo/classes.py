from abc import ABC,abstractmethod

class Arquivo(ABC):
    def __init__(self,nome:str,extensao:str,tamanho:float):
        self.nome=nome
        self._extensao= None
        self.tamanho=tamanho

    @property
    def extensao(self):
       
        return self._extensao  

    @extensao.setter
    def extensao(self ,ext:str):
        
        if(ext == "pdf" or self._extensao=="doc"):
            print(self._extensao)
            self._extensao=ext
        else:
           raise ValueError("Extensão invalida")    

   ''' def __str__(self):
        return f"arquivo: {self.nome}.{self.extensao} tam:{self.tamanho/1000000}mb.  e foi aberto com o {self.abrir()}"    
   '''

    @abstractmethod
    def abrir():
        pass    


class Pdf(Arquivo):
    def __init__(self, nome, tamanho):
        super().__init__(nome, extensao:'pdf', tamanho)

    def abrir(self):
        return f"adobe reader"

class Doc(Arquivo):

    def __init__(self, nome:str, tamanho:float):
            super().__init__(nome, extensao:'doc', tamanho)

    def abrir(self):
        return f"Word"
        

        