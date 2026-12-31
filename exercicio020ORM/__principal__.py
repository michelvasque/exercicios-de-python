from classes import *
print("-"*15)
print("Sistema de cadastrode pessoas e bairros")
print("-"*15)

while True :
 print("Menu de Opções")
 print("Digite 1 para cadastrar pessoa")
 print("Digite 2 para listar todas as pessoas")
 print("Digite 3 para Excluir uma pessoa desejada")
 print("Digite 4 para Atualizar uma pessoa desejada")
 print("Digite 5 para pesquisar um nome especifico")

 print("Digite 0 para Encerrar o programa")
 opcao=int(input("Digite a opção desejada:"))

 match opcao:
  case  1:
   cadastrar_pessoa()
  case 2:
   print("Pessoas e Bairros encontrados")
   print("-"*10)
   listar_pessoas()
   print("-"*10)
  case 3:
   deletar_pessoa() 
  case 4:
   atualizar_pessoas()
  case 5:
   listar_unica_pessoa() 
  
  case 0:
    print("Encerrando o programa ....")
    break
