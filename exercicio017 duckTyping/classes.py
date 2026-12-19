class Numero:

    def __init__(self,valor:int|float=0):

     self.valor=valor

    def dobrar(self):
           self.valor=self.valor*2 

    def __str__(self):
         return f"tenho o valor {self.valor} dentro do Número" 

    

class Lista:
    def __init__(self,lst:list=[]):
         self.valores=lst
         pass

    def dobrar(self):
        self.valores=self.valores+self.valores  

    def __str__(self):
             return f"tenho o valor {self.valores} dentro da Lista"

class Texto:
    def __init__(self,txt:str=""):
         self.texto=txt

    def dobrar(self):
        self.texto=self.texto+self.texto

    def __str__(self):
             return f"tenho o valor {self.texto} dentro do Texto"    

class Papel:
    def __init__(self):
            self.dobrado=False
    
    def dobrar(self):
        self.dobrado=True

    def __str__(self):
         return f"o papel está dobrado:, {self.dobrado}" 

class Casa:
     def __init__(self):
              pass

     def __str__(self):
             return f"Casinha" 


def tente_dobrar(objeto):
     try:
          objeto.dobrar()
     except:
          print("Tive dificuldades para dobrar o obj:",objeto.__class__.__name__)         
     
    
    
