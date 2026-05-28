def atividade_31():
    import random
    
    print('1 = pedra')
    print('2 = papel')
    print('3 = tesoura')
    
    usuario = int(input('Escolha de 1 a 3: '))
    
    escolha_maquina = random.randint(1,3)
    
    print(f'escolha da maquina: {escolha_maquina}')
    print(f'escolha do usuario: {usuario}')
    
    if usuario == escolha_maquina:
        print('Empate')
    
    elif usuario == 1 and escolha_maquina == 2:
        print('Maquina ganhou')
    
    elif usuario == 2 and escolha_maquina == 1:
        print('Você ganhou')
    
    elif usuario == 1 and escolha_maquina == 3:
        print('Você ganhou')
    
    elif usuario == 3 and escolha_maquina == 1:
        print('Maquina ganhou')
    
    elif usuario == 2 and escolha_maquina == 3:
        print('Maquina ganhou')
    
    elif usuario == 3 and escolha_maquina == 2:
        print('Você ganhou')
    
    else:
        print('Coloque um número de 1 a 3')