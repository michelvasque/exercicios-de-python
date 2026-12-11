from hashlib import sha256

class ContaBancaria:
    def __init__(self,id:int,titular:str,saldo:float,hash:str=None):
        self._id=id 
        self._titular=titular 
        self.__saldo=saldo 
        
        if(hash is None):
            hash=self.pede_senha()
        self.__hash=sha256(hash.encode()).hexdigest()
        

    @property
    def nome(self,nome):
        pass

    @nome.setter
    def nome(self,nome:str=None):
        chave =self.pede_senha()
        if self.validar_senha(chave):
            self._titular=chave
        else :
            print("senha incorreta")                   

   

    
    def validar_senha(self,chave:str)->bool:
        usuario=sha256(chave.encode()).hexdigest()
        if self.__hash!=usuario:
            
            return  False
        else:
            
            return True    
    
    def pede_senha(self) -> str:
        while True:
            senha=str(input("Senha:")).strip()
            if len(senha)>=6:
                break
        return senha    

        
    
    def sacar(self):
        pass

    
    def sacar(self,valor:float,chave:str=None):
           if chave is None:
            chave= self.pede_senha()
            
           if(self.validar_senha(chave)):
            if(self.__saldo<valor):
                print(f"Valor indisponivel para saque , sua conta tem{self.__saldo} ")
            else:
                self.__saldo=self.__saldo-valor 
                print(f"Saque efetuado com sucesso, seu saldo agora é de {self.__saldo}")   
    @property
    def depositar(self):
        pass

    @depositar.setter
    def depositar(self,valor):
        if(valor<=0):
            print("É apenas permitido deposito positivo e acima de zero")
        else:
            self.__saldo=self.__saldo+valor    
            print(f"Deposito realizado com sucesso , saldo atual é de {self.__saldo}")