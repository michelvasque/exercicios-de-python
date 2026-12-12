class Retangulo:
   def __init__(self,base:float=1,altura:float=1):       
           self._base=base 
           self._altura=altura
           self._area=self.medida()
           #print(self._area)  

           
   @property
   def base (self):
       pass

   @base.setter
   def base(self,valor:float=None):
      self._base=valor
      
        

           
      @property
      def altura(self):
          pass
   
      @altura.setter
      def altura(self,valor:float=None):
            self._altura=valor
         
            self.medida()      

       

   def medida(self,valBase=1,valAlt=1):
        if(valAlt==1 and valBase==1):
         
         if(self._base<0 or self._altura<0):
          return print("Erro , não aceita numero negativo")
         else :
          calculo=self._altura*self._base
          return f'base={self._base} altura={self._altura} area ={calculo}'       
        else:
            return f'base={valBase} , altura={valAlt} e area ={valAlt*valBase}'
            
                 