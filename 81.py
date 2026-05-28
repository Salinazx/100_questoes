def atividade_81():
    # Questão 81
    
    idades = []
    
    for i in range(8):
        idade = int(input(f"Digite a idade da {i+1}ª pessoa: "))
        idades.append(idade)
    
    media = sum(idades) / len(idades)
    
    pos_maiores_25 = []
    
    for i in range(len(idades)):
        if idades[i] > 25:
            pos_maiores_25.append(i)
    
    maior_idade = max(idades)
    
    pos_maior_idade = []
    
    for i in range(len(idades)):
        if idades[i] == maior_idade:
            pos_maior_idade.append(i)
    
    print("RESULTADOS")
    print(f"Média das idades: {media:.2f}")
    print("Posições com pessoas maiores de 25 anos:", pos_maiores_25)
    print(f"Maior idade digitada: {maior_idade}")
    print("Posições da maior idade:", pos_maior_idade)