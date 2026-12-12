class mae:
    def __init__(self,nome):
        self.nome=nome

    def fazer_pudim(self):
        print(f"{self.nome} faz pudim de doce de leite")

    def fritar_coxinha(self):
        print(f"{self.nome} faz coxinha de fgo")

class filho(mae):
 def fazer_pudim(self):
        print(f"{self.nome} faz pudim de chocolate em 20 minutos")


class filha(mae):
    def fritar_coxinha(self):
            print(f"{self.nome} faz coxinha de carne recheada com queijo")