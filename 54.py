def atividade_54():
    #questão 54
    
    mais_de_90kg = 0
    menos_50kg_160m = 0
    mais_100kg_190m = 0
    
    for i in range (1,8):
        
        peso = float(input(f'Quanto a pessoa {i} pesa?'))
        altura = float(input(f'Qual a altura da pessoa {i}?'))
        
        if peso < 50 and altura < 1.60:
            menos_50kg_160m = menos_50kg_160m + 1
            
        if peso > 100 and altura > 1.90:
            mais_100kg_190m = mais_100kg_190m + 1
            
        if peso > 90:
            mais_de_90kg = mais_de_90kg = 1
            
    media_altura = (altura + altura) / 7
    
    print('----------Estatisticas----------')
    print(f'Pessoas com mais de 90kg:{mais_de_90kg}')
    print(f'Pessoas que pesas menos que 50kg e medem menos que 1.60m:{menos_50kg_160m}')
    print(f'Pessoas que pesam mais que 100kg e medem mais de 1.90:{mais_100kg_190m}')
    print(f'Pessoas que pesam mais de 90kg:{mais_de_90kg}')