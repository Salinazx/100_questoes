def atividade_35():
    print('Carros Populares:')
    print('jeep renegade')
    print('honda civic')
    print('Carros de luxo:')
    print('lamborghini urus')
    print('land rover defender')
    carro = input('Olá, você deseja alugar qual carro? ').lower()
    
    if carro == ('lamborghini urus' or carro == 'land rover defender'):
        print('Preço por dia:150 reais.')
        dias = int(input(f'Quantos dias você deseja alguar o veículo {carro}?'))
        km = int(input(f'Já se passaram {dias} dias, quantos km você percorreu?'))
        preço_dias = dias * 150
        
        if km < 100:
            preço_km = km * 0.20
            total_preço = preço_km + preço_dias
            print(f'O preço total, considerando os km rodados e os dias {total_preço} reais.')
        
    elif carro == ('honda civic' or carro == 'jeep renegade'): 
        print('Preço por dia:90 reais.')
        dias = int(input(f'Quantos dias você deseja alugar o veículo {carro}?'))
        km = int(input(f'Já se passaram {dias} dias, quantos km você percorreu?'))
        preço_dias = dias * 90
        
        if km > 100:
            preço_km = km * 0.10
            total_preço = preço_km + preço_dias
            print(f'O preço total, considerando os km rodados e os dias {total_preço} reais.')
