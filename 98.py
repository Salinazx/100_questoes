def atividade_98():
    # Questão 98
    
    def SuperSomador(a, b):
    
        soma = 0
    
        if a > b:
            temp = a
            a = b
            b = temp
    
        for i in range(a, b + 1):
            soma = soma + i
    
        return soma
    
    x = int(input("Valor 1: "))
    y = int(input("Valor 2: "))
    
    print("Resultado:", SuperSomador(x, y))