def atividade_53():
    #Questão 53
    
    homens = 0
    mulheres = 0
    soma_idades = 0
    soma_idades_homens = 0
    mulheres_maior_20 = 0
    
    for i in range(1, 6):
        print(f'Pessoa {i}')
    
        idade = int(input('Idade: '))
        sexo = input('Sexo [M/F]: ')
    
        soma_idades += idade
    
        if sexo == 'M':
            homens += 1
            soma_idades_homens += idade
    
        elif sexo == 'F':
            mulheres += 1
    
            if idade > 20:
                mulheres_maior_20 += 1
    
    media_grupo = soma_idades / 5
    
    if homens > 0:
        media_homens = soma_idades_homens / homens
    else:
        media_homens = 0
    
    print('===== RESULTADOS =====')
    print(f'Homens cadastrados: {homens}')
    print(f'Mulheres cadastradas: {mulheres}')
    print(f'Média de idade do grupo: {media_grupo}')
    print(f'Média de idade dos homens: {media_homens}')
    print(f'Mulheres com mais de 20 anos: {mulheres_maior_20}')
    [15:49, 17/05/2026] 