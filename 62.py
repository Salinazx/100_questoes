def atividade_62():
    #Questão 62
    
    idades_registradas = 0
    contador_idades = 0
    idade_21 = 0
    contador_pessoas = 0
    
    while True:
        idade = int(input('Digite uma idade:'))
        continuar = input('Você deseja continuar (S/N)?')
    
        if idade == idade:
            idades_registradas = idades_registradas + 1
            contador_idades = contador_idades + idade
            contador_pessoas = contador_pessoas + 1
            
        if idade > 21:
            idade_21 = idade_21 + 1
            contador_idades = contador_idades + idade
            contador_pessoas = contador_pessoas + 1
    
        if continuar == 'N':
            break
        
    media_idade = round(contador_idades / contador_pessoas, 2)
    
    print('=====Resultados=====')
    print(f'Idades registradas:{idades_registradas}')
    print(f'Pessoas com 21 ou mais:{idade_21}')
    print(f'Media idade:{media_idade}')