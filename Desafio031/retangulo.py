class Retangulo:
    def __init__(self,base:float=1,altura:float=1):
        

        
           self._base=base 
           self._altura=altura
           self._area=self.medida()
           print(self._area)  

           
    @property
    def base (self):
       pass

    @base.setter
    def base(self):
       pass
       

    def medida(self):
        if(self._base<0 or self._altura<0):
         return print("Erro , não aceita numero negativo")
        else :
         calculo=self._altura*self._base
         return f'base={self._base} altura={self._altura} area ={calculo}'       