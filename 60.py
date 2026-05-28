def atividade_60():
    #Questão 60
    
    soma_idades = 0
    qtd_pessoas = 0
    
    maior_idade = -1
    nome_mais_velho = ""
    
    menor_idade_mulher = 999
    nome_mulher_jovem = ""
    
    homens_mais_30 = 0
    mulheres_menos_18 = 0
    
    while True:
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        sexo = input("Sexo (M/F): ").upper()
    
        soma_idades += idade
        qtd_pessoas += 1
    
        if idade > maior_idade:
            maior_idade = idade
            nome_mais_velho = nome
    
        if sexo == "F" and idade < menor_idade_mulher:
            menor_idade_mulher = idade
            nome_mulher_jovem = nome
    
        if sexo == "M" and idade > 30:
            homens_mais_30 += 1
    
        if sexo == "F" and idade < 18:
            mulheres_menos_18 += 1
    
        continuar = input("Deseja continuar? (S/N): ").upper()
    
        if continuar == "N":
            break
    
    media = soma_idades / qtd_pessoas
    
    print("\n===== RESULTADOS =====")
    print("Pessoa mais velha:", nome_mais_velho)
    print("Mulher mais jovem:", nome_mulher_jovem)
    print(f"Média de idade do grupo: {media:.2f}")
    print("Homens com mais de 30 anos:", homens_mais_30)
    print("Mulheres com menos de 18 anos:", mulheres_menos_18)