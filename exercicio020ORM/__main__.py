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

nova,status = Pessoa.get_or_create(nome="Junior",bairro="chácara")

if(status==True):
    print(f"nova pessoa {nova.nome} cadastradacom sucesso")
else:
    print("erro ao cadastrar")

#update de dados
try:
    pess=Pessoa.get_by_id(3)
    pess.nome="Marcelo Junior"
    pess.save()
except Pessoa.DoesNotExist:
    print("A pessoa a ser alterada não foi encontrada")   

#Exclusão de dados 
try:
 pess=Pessoa.get_by_id(3)
 pess.delete_instance()
 print("Apagado com sucesso")
except Pessoa.DoesNotExist:
 print("Erro ao deletar a pessoa")

#listagem de pessas
galera=Pessoa.select().order_by(Pessoa.nome)#select * from tab_pessoa

if galera.exists():
    for p in galera:
        print(f"{p.nome} mora no bairro : {p.bairro}")
else:
    print("Pessoa não encontrada")

db.close()