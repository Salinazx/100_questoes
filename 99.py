def atividade_99():
    # Questão 99
    
    def Potencia(base, exp):
    
        resultado = 1
    
        for i in range(exp):
            resultado = resultado * base
    
        return resultado
    
    x = int(input("Base: "))
    y = int(input("Expoente: "))
    
    print("Resultado:", Potencia(x, y))