def voto(idade):
    votos=int(2026-int(idade))
    voto=2026-votos
    print(voto)
    if(voto >=18 and voto<60):
        return print("Voto obrigatório")
       
    if(voto>=16 and voto<18 ):
        return print("Voto opcional")
    if(voto<16):
        return print("Voto proibido")
    else:
        return print('voto opcional')


print("--------Saiba a condição do voto pela idade---------")
idades=int(input('Digite sua idade'))
voto(idades)    


