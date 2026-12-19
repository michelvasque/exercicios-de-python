class Porta:
    def abrir(self):
        print(f"girar a maçaneta e  abra")

class empresa:
      def abrir(self):  
       print(f"vá até o poupatempo")

class ovo:
    def abrir(self):
        print("quebre o ovo")
class pedra:
 pass


#METODO DE PYTHONICO POLIMORFISMO DUCK TYPING

def tentar_abrir(objeto):
    try:
     objeto.abrir()     
    except: 
    
     print(f' erro ao abrir{objeto.__class__}') 