def atividade_36():
    print('O nosso programa funciona da seguinte forma:')
    print('Cada hora de atividade física no mês vale pontos')
    print('até 10h de atividade no mês: ganha 2 pontos por hora')
    print('de 10h até 20h de atividade no mês: ganha 5 pontos por hora')
    print('acima de 20h de atividade no mês: ganha 10 pontos por hora')
    print('A cada ponto ganho, o cliente fatura R$0,05 (5 centavos)')
    nome = input('Qual seu nome?')
    horas = int(input('Quantas horas de atividade você praticou dentro do nosso programa o ulitmo mês?'))
    
    if horas < 10:
        pontos = horas * 2
        dinheiro = pontos * 0.5
        print(f'Nome:{nome}.')
        print(f'Pontos obtidos:{pontos}.')
        print(f'Horas praticadas:{horas}.')
        print(f'(Saldo a receber:{dinheiro} reais')
    
    elif horas < 20:
        pontos = horas * 5
        dinheiro = pontos * 0.5
        print(f'Nome:{nome}.')
        print(f'Pontos obtidos:{pontos}.')
        print(f'Horas praticadas:{horas}.')
        print(f'(Saldo a receber:{dinheiro} reais')
        
    else:
        pontos = horas * 10
        dinheiro = pontos * 0.5
        print(f'Nome:{nome}.')
        print(f'Pontos obtidos:{pontos}.')
        print(f'Horas praticadas:{horas}.')
        print(f'Saldo a receber:{dinheiro} reais')