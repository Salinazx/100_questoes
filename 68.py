def atividade_68():
    #Questão 69
    
    qtd_mulheres = 0
    qtd_homens_100 = 0
    soma_peso_mulheres = 0
    maior_peso_homens = 0
    
    for i in range(8):
        sexo = input("Sexo [M/F]: ")
        peso = float(input("Peso: "))
    
        if sexo == "F":
            qtd_mulheres += 1
            soma_peso_mulheres += peso
    
        elif sexo == "M":
            if peso > 100:
                qtd_homens_100 += 1
    
            if peso > maior_peso_homens:
                maior_peso_homens = peso
    
    if qtd_mulheres > 0:
        media_mulheres = soma_peso_mulheres / qtd_mulheres
    else:
        media_mulheres = 0
    
    print("\n===== RESULTADOS =====")
    print(f"Quantidade de mulheres cadastradas: {qtd_mulheres}")
    print(f"Homens com mais de 100Kg: {qtd_homens_100}")
    print(f"Média de peso entre as mulheres: {media_mulheres:.2f} Kg")
    print(f"Maior peso entre os homens: {maior_peso_homens:.2f} Kg")