import peewee

db=peewee.SqliteDatabase("cad.db")

class Pessoa(peewee.Model):
    nome=peewee.CharField(max_length=40,unique=True,null=False)
    bairro=peewee.CharField(max_length=10)

    class Meta:
        database=db
        table_name="tab_pessoa"

db.connect()
db.create_tables([Pessoa])

#inclusão depessoas
def cadastrar_pessoa()->bool:

 nnome=str(input("Digite o nome da nova pessoa:"))
 nbairro=str(input("Digite o bairro da nova pessoa:"))
 nova,status = Pessoa.get_or_create(nome=nnome,bairro=nbairro)

 if(status==True):
        print(f"nova pessoa {nova.nome} cadastradacom sucesso")
 else:
        print("erro ao cadastrar")

     

#update de dados
def atualizar_pessoas():
 listar_pessoas()
 id=int(input("Digite o ID da pessoa a ser atualizada:"))
 opcao=input("Quer atualizar o nome ou bairro: [digite nome/bairro] :")
 if opcao=="nome":
   patualizar=str(input("Digite o novo nome:"))
   try:
    pess=Pessoa.get_by_id(id)
    pess.nome=patualizar
    pess.save()
    print(f"Nome da pessoa {patualizar} atualizado com sucesso ")
   except Pessoa.DoesNotExist:
    print("A pessoa a ser alterada não foi encontrada")   
 else:
     patualizar=str(input("Digite o novo bairro:"))
     try:
        pess=Pessoa.get_by_id(id)
        pess.bairro=patualizar
        pess.save()
        print(f"O novo bairro  {patualizar} atualizado com sucesso ")
     except Pessoa.DoesNotExist:
        print("A pessoa a ser alterada não foi encontrada")


#Exclusão de dados 
def deletar_pessoa():
 listar_pessoas()
 pdeletar=int(input("Digite o id da pessoa para deletar:"))
 try:
    pess=Pessoa.get_by_id(pdeletar)
    pess.delete_instance()
    print("Apagado com sucesso")
 except Pessoa.DoesNotExist:
    print("Erro ao deletar a pessoa")

#listagem de pessas
def listar_pessoas():
    galera=Pessoa.select().order_by(Pessoa.nome)#select * from tab_pessoa

    if galera.exists():
        for p in galera:
            print(f"id:{p.id} pessoa:{p.nome} mora no bairro : {p.bairro}")
    else:
        print("Pessoa não encontrada")

#listar uma unica pessoa
def listar_unica_pessoa():
   lpessoa=input("Digite o nome a ser pesquisado")
   try:     
        galera=Pessoa.select().where(Pessoa.nome.contains(lpessoa))

        if galera.exists():
            for p in galera:
                print(f"id:{p.id} pessoa:{p.nome} bairro : {p.bairro}")       
   except Pessoa.DoesNotExist:
      print("Erro ao pesquisar a pessoa")
db.close()