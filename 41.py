def atividade_41():
    num = int(input("Digite um valor inteiro e positivo: "))
    
    if num > 0:
        print("Contagem:", end=" ")
        i = 1
        while i <= num:
            print(i, end=" ") 
            i += 1
        print("Acabou")
    else:
        print("Número inválido!")