class Mensagem :
    def __init__(self,msg):
        self._msg=msg 
        self._tipo=None
        self._icone=None
        
    @property
    def msg(self):
        return self._msg

   
    
    
    def mostrar(self):
        print (f"mensagem : {self.msg} ")  


class Alerta(Mensagem):



    def mostrar(self):
        self._tipo="Alerta"
        self._icone="!!!!"
        print(f"Mensagem do tipo :{self._tipo} {self._icone}")
        print(f"{self.msg}")

class Erro(Mensagem):



    def mostrar(self):
        self._tipo="Erro"
        self._icone="XXXXX"
        print(f"Mensagem do tipo :{self._tipo} {self._icone}")
        print(f"{self.msg}")        


