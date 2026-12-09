class Avaliacao:
    def __init__(self,nome,disciplina,nota):
        self.nome=nome
        self.disciplina=disciplina
        self._nota=nota #atributo protegido
        #criando atributo validavel com property
    @property
    def nota(self): #getter
        return (f"A nota é {self._nota} na disciplina {self.disciplina}")

    @nota.setter
    def nota(self,valor):#setter
         if 0 <= valor <=10 :
            self._nota=valor
         else:
             print("Nota invalida") 
             self._nota=0
           

    


