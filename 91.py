def atividade_91():
    # Questão 91
    
    def Maior(a, b):
        if a > b:
            print("Maior:", a)
        if b > a:
            print("Maior:", b)
        if a == b:
            print("Valores iguais")
    
    x = int(input("Digite um valor: "))
    y = int(input("Digite outro valor: "))
    
    Maior(x, y)