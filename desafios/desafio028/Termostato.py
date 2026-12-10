class Termostato:
    def __init__(self):
        self.__temperatura=24 #atributo private

    @property
    def temperatura(self): #getter
        return f"A temperatura está em {self.__temperatura}"


    @temperatura.setter
    def temperatura (self,valor): # Analisa se o ajuste de temp foi para cima (+) ou para baixo(-)
       match valor:
           case "-":
               if self.__temperatura<=16: #minimo que pode reduziré 16
                   print("Já está na temperatura minima de 16 graus")
               else:   
                self.__temperatura=self.__temperatura-0.5
                print(f"Temperatura foi reduzida em 0.5 e agora está em {self.__temperatura} graus")

           case "+":
               if self.__temperatura>=30: # maximo que pode aumentar é 30
                print("Já está na temperatura máxima de 30 graus")
               else: 
                self.__temperatura=self.__temperatura+0.5
                print(f"Temperatura foi aumentada em 0.5 e agora está em {self.__temperatura} graus")   



