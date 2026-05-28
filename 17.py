def atividade_17():
    velocidade = float(input('Qual a velocidade em km/h que você anda em uma avenida?'))
    if velocidade>80:
        excesso_velocidade1 = velocidade - 80
        excesso_velocidade2 = excesso_velocidade1 * 5
        print(f'Você foi multado no valor de {excesso_velocidade2} reais por andar sobre a velocidade permitida.')
    elif velocidade<80:
        print('Velocidade permitida, você não foi multado.')