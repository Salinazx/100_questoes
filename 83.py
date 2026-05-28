def atividade_83():
    # Questão 83
    
    import random
    
    vetor = []
    
    for i in range(20):
        numero = random.randint(0, 99)
        vetor.append(numero)
    
    print("Vetor gerado:")
    for i in range(20):
        print(vetor[i])
    
    vetor.sort()
    
    print("Vetor ordenado:")
    for i in range(20):
        print(vetor[i])