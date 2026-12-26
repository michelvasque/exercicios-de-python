
lista=[]

lista=str(input("Digite uma expressão"))



if(lista.count("(")==lista.count(")")):
    print("Expressão aceita")
else:
    print("Expressão faltando um parenteses ") 
    print(f"qtd de parenteses ( : {lista.count("(")}")
    print(f"qtd de parenteses ) : {lista.count(")")}")
    print(f"a expressão foi : {lista}")   