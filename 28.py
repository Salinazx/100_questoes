def atividade_28():
    largura = float(input('Qual a largura do seu terreno?'))
    compri= float(input('Qual o comprimento do seu terreno?'))
    total_mq = largura + compri
    if total_mq < 99:
        print(f'Metros quadrados:{total_mq}m².')
        print('Terreno popular.')
    elif  total_mq < 499:
        print(f'Metros quadrados:{total_mq}m².')
        print('Terreno master.')
    else:
        print(f'Metros quadrados:{total_mq}m².')
        print('Terreno vip.')