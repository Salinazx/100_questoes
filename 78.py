def atividade_78():
    # Questão 68
    
    vetor = []
    
    for i in range(15):
        numero = int(input('Digite um numero: '))
    
        if numero % 10 == 0:
            vetor.append(numero)
    
    print(vetor)