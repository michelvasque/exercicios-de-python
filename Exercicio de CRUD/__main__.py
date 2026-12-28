from crud import *

def exibir_menu():
   print("\n"+"="*30)
   print("   SISTEMA DE CADASTRO")
   print("="*30)
   print("1 - Cadastrar Pessoa")
   print("2 - Listar Pessoas")
   print("3 - Atualizar Pessoa")
   print("4 - Excluir Pessoa")
   print("5 - Busca por nome")
   print("0-  Sair")
   print("="*30)


def main():

 #cadastro_em_massa()

 #chama a função criar banco em crud.py
 if not criar_banco():
  print ("Algum problema aconteceu ao criar o banco")
  print(criar_banco())
  #raise para o programa se der erro ao criar o banco 
  raise SystemExit 
 
 while True:
  exibir_menu()
  opcao=input("Escolha a opção desejada:").strip()

  match opcao:
    case "1":
      if not cadastrar_pessoa():
        print("[ERRO] não foi possível cadastrar a pessoa ")
     
    case "2":
      if not listar_pessoa():
        print("[ERRO] não foi possível mostrar a listagem ")
    case "3":
       if not atualiza_pessoa():
               print("[ERRO] não foi possível atualizar o cadastro ")
    case "4":
       if not excluir_pessoa():
               print("[ERRO] não foi possível excluir a pessoa ")
    case "5":
       if not buscar_pessoa_por_nome():
               print("[ERRO] não foi possível buscar os dados ")
    case "0":
       print("Encerrando Sistema ...")
       break
    case _:
      print("[erro] opção invalida , escolha entre 0 e 5")

  input("Pressione enter para continuar ...")  
if __name__=="__main__":
    main()