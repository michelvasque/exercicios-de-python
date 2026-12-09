from Avaliacao import*

def main():
   
 n1=Avaliacao("michel","SO",9)
 print(n1.__dict__)
 n1.nota=200
 print(n1.__dict__)
if __name__=="__main__":
   main()  