def atividade_34():
    peso = float(input('Qual o seu peso? '))
    altura = float(input('Qual a sua altura? '))
    
    total = peso / (altura ** 2)
    
    total1 = round(total, 1)
    
    if total1 < 18.5:
        print(f'IMC: {total1}')
        print('Você está abaixo do peso.')
    
    elif total1 < 25:
        print(f'IMC: {total1}')
        print('Você está no peso ideal.')
    
    elif total1 < 30:
        print(f'IMC: {total1}')
        print('Você está sobrepeso.')
    
    elif total1 < 40:
        print(f'IMC: {total1}')
        print('Você está obeso.')
    
    else:
        print(f'IMC: {total1}')
        print('Você está em obesidade mórbida, procure ajuda')