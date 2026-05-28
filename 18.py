def atividade_18():
    ano_nascimento = int(input('Qual é o ano em que você nasceu?'))
    calculo_1 = ano_nascimento + 2026
    calculo_2 = calculo_1 - ano_nascimento
    idade = calculo_2 - ano_nascimento
    anos_para_poder_votar = idade - 16
    if idade>16:
        print(f'Você tem {idade}')
        print('Você DEVE votar')
    elif idade<16:
        print(f'Você ainda não pode votar com {idade} anos, espere {anos_para_poder_votar} anos para poder votar')