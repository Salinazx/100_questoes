def atividade_93():
    # Questão 93
    
    def Contador(inicio, fim, incremento):
    
        i = inicio
    
        while i <= fim:
            print(i, ">>", end=" ")
            i = i + incremento
    
        print("FIM")
    
    a = int(input("Inicio: "))
    b = int(input("Fim: "))
    c = int(input("Incremento: "))
    
    Contador(a, b, c)