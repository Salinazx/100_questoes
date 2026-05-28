def atividade_55():
    #Questão 55
    
    import random
    
    escolha_computador = random.randint(1, 10)
    
    escolha_jogador = int(input('Escolha um número de 1 a 10 e tente acertar o número sorteado: '))
    
    if escolha_computador == escolha_jogador:
        print('Você acertou!')
        print(f'Número escolhido: {escolha_jogador}')
        print(f'Número sorteado: {escolha_computador}')
    
    else:
        print('Você errou :(, tente novamente')
        print(f'Número escolhido: {escolha_jogador}')
        print(f'Número sorteado: {escolha_computador}')