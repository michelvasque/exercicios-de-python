class Numero:
    def __init__(self,valor:int|float=0):
        self.numero=valor

    def dobrar(self):
        self.numero=self.numero*2
        

    def __str__(self):
        return (f"Tem o valor{self.numero} dentro do valor")

class Texto:
    def __init__(self,texto:str=""):
        self.texto=texto

    def dobrar(self):
        self.texto=self.texto+self.texto

    def __str__(self):
            return f" valor{self.texto} dentro do texto"

class Lista:
    def __init__(self,lista:list):
        self.lista=lista

    def dobrar(self):
        self.lista=self.lista+self.lista

    def __str__(self):
            return (f"Tem o valor{self.lista} dentro da lista")

class Papel:
    def __init__(self):
        self.dobrado=False

    def dobrar(self):
        self.dobrado=True

    def __str__(self):
            return (f"O papel está dobrado {self.dobrado} ")
class Casa:
    def __init__(self):
        pass

    def __str__(self):
            return (f"Casinha")

# metodo duck typing

def tente_dobrar(objeto):
     try:
          objeto.dobrar()
     except:
          print(f"erro ao dobrar o objeto{objeto.__class__}")     


    