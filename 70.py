def atividade_70():
    #Questão 70
    
    quantidade_termos = int(input("Quantos termos da sequência? "))
    
    primeiro_numero = 0
    segundo_numero = 1
    
    print("Sequência de Fibonacci:")
    
    for i in range(quantidade_termos):
        print(primeiro_numero, end=" ")
    
        proximo_numero = primeiro_numero + segundo_numero
        primeiro_numero = segundo_numero
        segundo_numero = proximo_numero