class ContaBancaria:
    def __init__(self,id,titular,saldo,hash):
        self._id=id 
        self._titular=titular 
        self.__saldo=saldo 
        self.__hash=hash
        self.estado=""

    @property
    def nome(self,nome):
        pass

    @nome.setter
    def nome(self,nome):
        self._titular=nome

    @property
    def validar_senha(self):
        pass

    @validar_senha.setter
    def validar_senha(self,chave):
        if self.__hash!=chave:
            print("Senha errada")
            return  False
        else:
            print("senha correta")
            return True    

    def pede_senha(self):
       pass

        
    @property
    def sacar(self):
        pass

    @sacar.setter
    def sacar(self,valor):
           if(self.__saldo<valor):
               print(f"Valor indisponivel para saque , sua conta tem{self.__saldo} ")
           else:
             self.__saldo=self.__saldo-valor 
             print("Saque efetuado com sucesso")   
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