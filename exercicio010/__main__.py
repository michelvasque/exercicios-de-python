from Avaliacao import*

def main():
   
 n1=Avaliacao("michel","Programação",9)
 print(n1.__dict__)
 
 n1.nota=10
 print(n1.nota)
 print(n1.__dict__)
if __name__=="__main__":
   main()  