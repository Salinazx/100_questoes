def atividade_77():
    #Questão 77
    
    nomes = []
    
    for i in range(7):
        nome = input("Digite um nome: ")
        nomes.append(nome)
    
    for i in range(6, -1, -1):
        print(nomes[i])