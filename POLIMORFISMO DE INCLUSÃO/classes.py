class Mae:
    def __init__(self,nome:str=""):
        self.nome=nome

    def fazer_pudim(self):
        print(f"{self.nome} faz pudim com leite condensado")


    def fritar_coxinha(self):
        print(f"{self.nome} frita coxinha no óleo de soja")

#metodo que faz polimorfismo de inclusão(sobreescrição) no metodo da classe mãe frita coxinha
class Filho(Mae):
    def fritar_coxinha(self):
             
             print(f"{self.nome} frita coxinha com óleo de coco")  

class Filha(Mae):      
 #metodo que faz polimorfismo de inclusão(sobreescrição) no metodo da classe mãe fazer pudim   
    def fazer_pudim(self):
         
         print(f"{self.nome} faz pudim de chocolate com leite")        