def atividade_50():
    import random
    
    acima_de_5 = 0
    divisiveis_3 = 0
    
    print("Números sorteados:")
    
    for i in range(20):
        numero = random.randint(0, 10)
        print(numero, end=" ")
    
        if numero > 5:
            acima_de_5 += 1
    
        if numero % 3 == 0:
            divisiveis_3 += 1
    
    print("\n\nQuantidade acima de 5:", acima_de_5)
    print("Quantidade divisíveis por 3:", divisiveis_3)