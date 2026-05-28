def atividade_79():
    # Questão 79
    
    vetor = []
    
    for i in range(10):
        vetor.append(int(input('Digite um numero: ')))
    
    print("Vetor:", vetor)
    
    for i in range(10):
        if vetor[i] % 2 == 0:
            print("Número par:", vetor[i], "posição:", i)
            