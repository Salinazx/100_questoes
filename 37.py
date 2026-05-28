def atividade_37():
    nome = input('Nome do funcionario: ')
    genero = input('Genero (F/M): ').upper()
    salario = float(input('Salario atual: '))
    tempo_na_empresa = int(input('Anos na empresa: '))
    
    if genero == 'F':
        if tempo_na_empresa < 15:
            aumento = salario + salario * 0.5
            
        elif tempo_na_empresa < 20:
            aumento = salario + salario * 0.12
            
        else:
            aumento = salario + salario * 0.23
    
        print(f'Funcionaria: {nome}')
        print(f'Aumento salarial: {aumento}')
    
    elif genero == 'M':
        if tempo_na_empresa < 20:
            aumento = salario + salario * 0.3
            
        elif tempo_na_empresa < 30:
            aumento = salario + salario * 0.13
        
        else:
            aumento = salario + salario * 0.25
        
        print(f'Funcionario: {nome}')
        print(f'Aumento salarial: {aumento}')