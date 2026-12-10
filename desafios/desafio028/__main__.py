from Termostato import *

def main():
 t1=Termostato()
 print(t1.__dict__)
 print(t1.temperatura)
 t1.temperatura="-"
 t1.temperatura="-"
 t1.temperatura="-"
 print(t1.__dict__)

 
 pass
if __name__=="__main__":
 main()    