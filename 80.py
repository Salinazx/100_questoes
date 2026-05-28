def atividade_80():
    #Questão 80
    
    import random
    
    vetor = []
    
    for i in range(30):
        numero = random.randint(1, 15)
        vetor.append(numero)
    
    print(vetor)
    
    chave = int(input("Digite um número de 1 a 15 (chave): "))
    
    quantidade = 0
    
    print("A chave foi encontrada nas posições:")
    
    for i in range(len(vetor)):
        if vetor[i] == chave:
            print(i, end=" ")
            quantidade = quantidade + 1
    
    print(f'A chave apareceu {quantidade} vez(es)')