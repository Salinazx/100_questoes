def atividade_63():
    #Questão 63
        
    quantidade = 0
    soma = 0
    pares = 0
    menor = None
    
    while True:
        numero = int(input("Digite um número: "))
    
        quantidade += 1
        soma += numero
    
        if menor is None or numero < menor:
            menor = numero
    
        if numero % 2 == 0:
            pares += 1
    
        continuar = input("Deseja continuar? (S/N): ").upper()
    
        if continuar == "N":
            break
    
    media = soma / quantidade
    
    print(f"Somatório: {soma}")
    print(f"Menor valor: {menor}")
    print(f"Média: {media:.2f}")
    print(f"Quantidade de pares: {pares}")