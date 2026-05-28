def atividade_75():
    #Questão 75
    
    vetor = []
    
    a = 1
    b = 1
    
    for i in range(15):
        vetor.append(a)
        a, b = b, a + b
    
    print(vetor)