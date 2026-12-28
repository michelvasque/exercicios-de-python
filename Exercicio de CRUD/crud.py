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
    nome=str(input("Digite o nome para busca ou deixe vazio para buscar todos os nomes"))
    if not nome:
        with sqlite3.connect(NOME_BANCO)as db:
         
         db.row_factory=sqlite3.Row
         cur=db.cursor()
         cur.execute("SELECT * FROM pessoas")
         print("-----Essas são todas as pessoas encontradas ------")
         for i in cur:
          print(f"---> {i['nome']} com  :{i['altura']} de altura")
         return True
    else:  
       with sqlite3.connect(NOME_BANCO)as db:
         db.row_factory=sqlite3.Row
         cur=db.cursor()
         cur.execute("SELECT * FROM pessoas WHERE nome like ?",(f"%{nome}%",)) 
        #print(cur[0])
         for i in cur :
          print(f"A pessoa encontrada foi : {i['nome']} com a altura de {i['altura']}")          
         return True


def atualiza_pessoa()->bool:
   pass

def excluir_pessoa()->bool:
   pass

def buscar_pessoa_por_nome()->bool:
   pass
