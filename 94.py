def atividade_94():
    # Questão 94
    
    def Fibosta(n):
    
        a = 1
        b = 1
        cont = 1
    
        while cont <= n:
            print(a, ">>", end=" ")
            aux = a + b
            a = b
            b = aux
            cont = cont + 1
    
        print("FIM")
    
    x = int(input("Quantos termos: "))
    
    Fibosta(x)