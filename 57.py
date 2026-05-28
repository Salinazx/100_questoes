def atividade_57():
    #Questão 57
    
    homens = 0
    mulheres = 0
    
    
    while True:
        sexo = input('Qual é o seu sexo (M/F)?')
        dinheiro = float(input('Quanto você ganha?'))
        
        if sexo == 'M':
            homens = dinheiro + dinheiro
            
        elif sexo == 'F':
            mulheres = dinheiro + dinheiro
    
        continuar = input('Você deseja continuar (S/N)?')
        
        if continuar == 'N':
            break
    
    print(f'Total de salario a ser pago as mulheres:{mulheres}.')
    print(f'Total de salario a ser pago aos homens:{homens}.')