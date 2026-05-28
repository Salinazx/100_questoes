def atividade_59():
    #Questão 59
    
    maior_idade = 0
    qtd_homens = 0
    soma_idade_homens = 0
    
    idade_mulher_mais_jovem = None
    
    while True:
        sexo = input("Sexo [M/F]: ").strip().upper()
        idade = int(input("Idade: "))
    
        if idade > maior_idade:
            maior_idade = idade
    
        if sexo == "M":
            qtd_homens += 1
            soma_idade_homens += idade
    
        elif sexo == "F":
            if idade_mulher_mais_jovem is None or idade < idade_mulher_mais_jovem:
                idade_mulher_mais_jovem = idade
    
        continuar = input("Quer continuar? [S/N]: ").strip().upper()
    
        if continuar == "N":
            break
    
    if qtd_homens > 0:
        media_homens = soma_idade_homens / qtd_homens
    else:
        media_homens = 0
    
    print("\n===== RESULTADOS =====")
    print(f"Maior idade lida: {maior_idade}")
    print(f"Quantidade de homens cadastrados: {qtd_homens}")
    
    if idade_mulher_mais_jovem is not None:
        print(f"Idade da mulher mais jovem: {idade_mulher_mais_jovem}")
    else:
        print("Nenhuma mulher foi cadastrada.")
    
    print(f"Média de idade entre os homens: {media_homens:.2f}")