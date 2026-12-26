from abc import ABC,abstractmethod
#classe mãe Pagamento que é abstrata
class Pagamento (ABC):
    #inicializa o atributo protegido
    def __init__(self):
        self._valor=None

    #getter do atributo protegido
    @property
    def valor (self):
       return self._valor

     #setter do atributo protegido verificando se é positivo ou negativo(erro)
    @valor.setter
    def valor (self,valor):
        if(valor<0):
            raise ValueError("Erro, não pode usar valores negativos")
        else:
            self._valor=valor

    #metodo para formatar o valor com casas decimais
    @property
    def fvalor(self):
        return f"R${self._valor:,.2f}"




    @abstractmethod
    def pagar():
        pass   

#classe filha
class Boleto(Pagamento):
    #metodo para pagamento via boleto chamando o metodo fvalor que formata o valor para ptbr
    def pagar(self,valor):
     try:
      self.valor=valor
      print(f"Pagamento de {self.fvalor} confirmado via boleto")
     except Exception as e:
       print(f"Falha no pagamento de {self.fvalor} via Boleto ")

#classe filha
class Pix(Pagamento):
     #metodo para pagamento via Pix  chamando o metodo fvalor que formata o valor para ptbr
    def pagar(self,valor):
       try:
            self.valor=valor
            print(f"Pagamento de {self.fvalor} confirmado via pix")
       except Exception as e:
             print(f"Falha no pagamento de {self.fvalor} via Pix")
        
     
        

#classe filha
class Credito(Pagamento):
     #metodo para pagamento via crédito chamando o metodo fvalor que formata o valor para ptbr
    def pagar(self,valor:float):
       try:
            self.valor=valor
            print(f"Pagamento de {self.fvalor} confirmado via crédito")
       except Exception as e:
             print(f"Falha no pagamento de {self.fvalor} via Crédito ")
      
          

def finalizar_compra(tipo_pag:Pagamento,valor:float):
    tipo_pag.pagar(valor)