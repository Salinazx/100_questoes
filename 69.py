def atividade_69():
    #Questão 69
    
    primeiro_termo = int(input("Primeiro termo: "))
    razao = int(input("Razão: "))
    
    termo = primeiro_termo
    soma = 0
    
    print("PA:")
    
    for i in range(10):
        print(termo, end=" ")
    
        soma += termo
        termo += razao
    
    print(f"Soma dos valores da sequência: {soma}")