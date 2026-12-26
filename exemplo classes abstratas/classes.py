from abc import ABC,abstractmethod
class Pessoa(ABC):
   def __init__(self,nome,idade):
      self.nome=nome 
      self.idade=idade 

  
   def fazer_aniversario(self):
      self.idade+=1
      return f" A pessoa {self.nome} fez aniversário e está com {self.idade} anos de idade"

   @abstractmethod
   def estuda(self):
      pass

class Aluno(Pessoa):
   def __init__(self,nome,idade, curso, turma):
      super().__init__(nome,idade)
      self.curso=curso 
      self.turma=turma

   def fazer_maticula():
      print("Fez matricula em outro curso")

   def estuda(self):
      return f"O Aluno {self.nome} estuda para passar em provas da escola " 


class Professor(Pessoa):
    def __init__(self, nome, idade,especialidade,nivel):
       super().__init__(nome, idade)   
       self.especialidade=especialidade
       self.nivel=nivel

    def dar_aula(self):
       print(f"Professor(a) {self.nome} está dando aula")

    def estuda(self):
       print(f"Professor(a) {self.nome} é especiliatista em {self.especialidade} no nivel {self.nivel}")      

     
                  
      