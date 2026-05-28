def atividade_52():
    soma_idade = 0
    maiores_18 = 0
    menores_18 = 0
    menores_5 = 0
    maior_idade = 0
    
    for i in range(10):
        idade = int(input('Qual a sua idade? '))
    
        soma_idade += idade
    
        if idade < 5:
            menores_5 += 1
        elif idade < 18:
            menores_18 += 1
        elif idade > 18:
            maiores_18 += 1
    
        if idade > maior_idade:
            maior_idade = idade
    
    media_idade = soma_idade / 10
    
    print('------- estatísticas -------')
    print(f'Idade média: {media_idade}')
    print('----------------------------')
    print(f'Maiores de 18: {maiores_18}')
    print('----------------------------')
    print(f'Menores de 18: {menores_18}')
    print('----------------------------')
    print(f'Menores de 5: {menores_5}')
    print('----------------------------')
    print(f'Maior idade: {maior_idade}')