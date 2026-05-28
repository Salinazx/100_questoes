def atividade_89():
    # Questão 89
    
    def Gerador(msg, vezes, borda):
    
        if borda == 1:
            print("+-------=======------+")
        if borda == 2:
            print("~~~~~~~~:::::::~~~~~~~")
        if borda == 3:
            print("<<<<<<<<------->>>>>>>")
    
        for i in range(vezes):
            print(msg)
    
        if borda == 1:
            print("+-------=======------+")
        if borda == 2:
            print("~~~~~~~~:::::::~~~~~~~")
        if borda == 3:
            print("<<<<<<<<------->>>>>>>")
    
    
    Gerador("Portugol Studio", 3, 2)