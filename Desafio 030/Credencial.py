from hashlib import sha256

class Credencial:
   def __init__(self):
      self.__hash_senha= None

   @property
   def senha(self):
      return self.__hash_senha

   @senha.setter
   def senha(self,chave):
     if len(chave)>0:
        self.__hash_senha=sha256(chave.encode('utf-8')).hexdigest()
     else:
        raise ValueError("senha invalida")   


   def validar (self,comp):
      usuario=sha256(comp.encode('utf-8')).hexdigest()
      if usuario==self.__hash_senha:    
        print("Acesso permitido")
      else: 
         print("Acesso negado")     
      