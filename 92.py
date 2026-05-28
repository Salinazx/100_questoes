def atividade_92():
    # Questão 92
    
    def ParOuImpar(n):
        if n % 2 == 0:
            print("PAR")
        if n % 2 == 1:
            print("IMPAR")
    
    x = int(input("Digite um numero: "))
    
    ParOuImpar(x)