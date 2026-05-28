def atividade_97():
    # Questão 97
    
    def Maior(a, b, c):
        maior = a
    
        if b > maior:
            maior = b
        if c > maior:
            maior = c
    
        return maior
    
    x = int(input("Digite numero 1: "))
    y = int(input("Digite numero 2: "))
    z = int(input("Digite numero 3: "))
    
    print("Maior:", Maior(x, y, z))