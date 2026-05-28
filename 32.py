def atividade_32():
    import random
    
    usuario = int(input('Tente adivinhar o número de 1 a 5:'))
    
    numero = random.randint(1,5)
    
    if numero == usuario:
        print('Você acertou!')
    
    else:
        print('Você errou, tente novamente')