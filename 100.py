def atividade_100():
    # Questão 100 acabou
    
    def Media(n1, n2):
        return (n1 + n2) / 2
    
    def Situacao(media):
    
        if media >= 7:
            return "APROVADO"
        if media >= 5:
            return "RECUPERACAO"
        return "REPROVADO"
    
    a = float(input("Nota 1: "))
    b = float(input("Nota 2: "))
    
    m = Media(a, b)
    
    print("Media:", m)
    print("Situacao:", Situacao(m))