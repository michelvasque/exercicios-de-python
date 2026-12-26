import sqlite3
from datetime import datetime , date , timedelta

busca =input("Qual pessoa está procurando:".strip())

try:
    # Cria o banco meubanco.db ou abre o existente e com o with (boa pratica) assim que terminar todos os 
    #comando dentro do with , libera toda a memória
    with sqlite3.connect("banco.db")as conexao:
        hoje=date.today()
        conexao.row_factory=sqlite3.Row
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM amigos WHERE nome LIKE ?",(F"%{busca}%",))


        # Consulta os usuários cadastrados


        # fetchall() pega todos os registros do banco e tras para memória principal
        # usuario = cursor.fetchall()

        total=0
        for total,i in enumerate(cursor,start=1):
            nasc=i['nascimento']
            try:
             formatado=date.fromisoformat(str(nasc))
             japassou=(hoje.month,hoje.day)>=(formatado.month,formatado.day)
             idade=hoje.year-formatado.year-(0 if japassou else 1)

            except ValueError:
               print(f"{nasc} é uma data invalida")
            print(f"amigo {i['nome']} nasceu em {formatado:%d/%m/%Y} e tem {idade} anos")

        if(total==0):
            print(f"Nenhum usúario encontrado com {busca}")
        else:    
         print(f"total encontrado:{total} com {busca}")      
#except de erro de banco
except sqlite3.Error as erro:
    print("Falha no banco",erro)

#except de erro generico            
except Exception as erro:
    print("Erro ao tentar efetuar as ações ",erro)            



 
