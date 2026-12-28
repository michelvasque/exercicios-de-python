import sqlite3
NOME_BANCO="cadastro.db"

def criar_banco()->bool:
    try:
      with sqlite3.connect(NOME_BANCO) as db:
         cur =db.cursor()
         cur.execute("CREATE TABLE IF NOT EXISTS pessoas(cod INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, altura REAL NOT NULL);")
         
      return True
    except sqlite3.Error as erro :
        print(f"Falha na criação do banco:{erro}")  

def cadastro_em_massa():
      cad_pessoas=[
         ("1","Gustavo","1.84"),
         ("2","Gabriela","1.63"),
         ("3","Pedro","2.02"),
         ("4","Junior","1.90"),
      ]   

      try:
         with sqlite3.connect(NOME_BANCO)as db:
            cur=db.cursor()
            cur.executemany("INSERT INTO pessoas (cod,nome,altura) VALUES(?,?,?) ",cad_pessoas) 
             
      except sqlite3.Error as erro: 
         print("[ERRO] falha ao fazer cadastro em massa")     

def cadastrar_pessoa()-> bool:
    #validação dos dados

    nome=str(input("Digite o nome:").strip())
    if not nome:
       print("[ERRO] Nome é obrigatório")
       return False
 
    altura=float(input("Digite a altura:").strip().replace(",","."))
    if not altura:
       print("[ERRO], altura é obrigatória")
       return False
    try:
          alt=float(altura)
          if(alt<=0.30 or alt>3.0):
             print("[ERRO] Valor incoerente com a altura")
             return False
    except ValueError:
          print("[ERRO] a altura precisa ser um numero")  
          return False 
          
     
    try:
       with sqlite3.connect(NOME_BANCO)as db:
          cur=db.cursor()
          cur.execute("INSERT INTO pessoas(nome,altura) VALUES(?,?)",(nome,altura))
          print(f"Cadastro de {nome} efetuado com sucesso")
          return True

           
    except sqlite3.Error as erro:
       print("Erro ao cadastrar",erro)
       return False 

def listar_pessoa()->bool:
    nome=str(input("Digite o nome para busca ou deixe vazio para buscar todos os nomes :"))
    if not nome:
        with sqlite3.connect(NOME_BANCO)as db:
         
         db.row_factory=sqlite3.Row
         cur=db.cursor()
         cur.execute("SELECT * FROM pessoas")
         print("-----Essas são todas as pessoas encontradas ------")
         for i in cur:
          print(f"--->id:{i['cod']} --- nome: {i['nome']} --- altura: :{i['altura']} ")
         return True
    


def atualiza_pessoa()->bool:
   print("Antes de atualizar algum dado primeiro liste as pessoas")
   opcao=int(input("Pressione 1 para listar as pessoas"))
   if opcao == 1:
      listar_pessoa()
      ident=int(input("Digite o id da pessoa que vai ser modificado:"))
      print("--"*15)
      nome=str(input("Digite o novo nome :"))
      print("--"*15)
      altura=input("digite a nova altura:")
      print(f"Os dados alterados ficaram : nome:{nome} , altura :{altura}")
   
   try: 

         with sqlite3.connect(NOME_BANCO)as db:       
            db.row_factory=sqlite3.Row
            cur=db.cursor()
            cur.execute("UPDATE pessoas SET nome = ? , altura = ? WHERE cod = ?",(nome,altura,ident))
            print("Dados atualizados com sucesso")
            return True

   except sqlite3.Error as erro:
    print("Erro ao atualizar no banco ", erro) 
       


def excluir_pessoa()->bool:
   pass

def buscar_pessoa_por_nome()->bool:
   print ("------ Busca por nome -----")
   termo=input("Digite o nome (ou parte dele) para buscar :")
   if not termo:
      print("nenhum termo informado ")
      return False

   try:
      with sqlite3.connect(NOME_BANCO) as db:
         db.row_factory=sqlite3.Row
         cur=db.cursor()
         cur.execute("SELECT cod, nome, altura FROM pessoas WHERE nome LIKE ? ORDER BY nome ;",(f"%{termo}%",))
         print("aqui1")

         


         if not cur:
            print("[AVISO] nenhuma pessoa cadastrada no banco com esse valor")
            
            return True
         
         for i in cur:
            print('-'*10)
            print(f" id:{i['cod']}, nome:{i['nome']} , altura:{i['altura']}")
            print('-'*10)
            
            
         return True    
         
   except sqlite3.Error as erro:
      print("ERRO , falha ao buscar no banco ",erro)   
      return False
