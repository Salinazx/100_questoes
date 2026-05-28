def atividade_58():
    maior_idade = 0
    quant_homens = 0
    soma_idade_homens = 0
    
    menor_idade_mulher = 0
    quant_mulheres = 0
    
    while True:
        sexo = input("Digite o sexo (M/F): ").upper()
        idade = int(input("Digite a idade: "))
    
        if idade > maior_idade:
            maior_idade = idade
    
        if sexo == "M":
            quant_homens += 1
            soma_idade_homens += idade
    
        if sexo == "F":
            quant_mulheres += 1
            if quant_mulheres == 1:
                menor_idade_mulher = idade
            elif idade < menor_idade_mulher:
                menor_idade_mulher = idade
    
        continuar = input("Deseja continuar? (S/N): ").upper()
    
        if continuar == "N":
            break
    
    if quant_homens > 0:
        media_homens = soma_idade_homens / quant_homens
    else:
        media_homens = 0
    
    print("RESULTADOS")
    print("Maior idade lida:", maior_idade)
    print("Quantidade de homens cadastrados:", quant_homens)
    
    if quant_mulheres > 0:
        print("Idade da mulher mais jovem:", menor_idade_mulher)
    else:
        print("Nenhuma mulher foi cadastrada.")
    
    print("Média de idade entre os homens:", media_homens)