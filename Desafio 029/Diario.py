class Diario:
    def __init__(self):
     self.__segredos=[]
     self.senha=""

    @property
    def escrever(self):
      print(self.__segredos)
    
    @escrever.setter
    def escrever(self,msg):
      self.__segredos.append(msg)
      #6print(f"o Segredo foi escrito com sucesso ")

    def ler(self,senha):
      if senha == "123":
       for segredos in self.__segredos:
         i=0
         print("Esses são os segredos no diario",segredos)
         i+=1
      else:
         print("senha errada")    
    
  