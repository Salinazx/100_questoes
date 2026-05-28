def atividade_49():
    pares = 0
    impares = 0
    
    for i in range(6):
        numero = int(input("Digite um número: "))
    
        if numero % 2 == 0:
            pares += 1
        else:
            impares += 1
    
    print("Quantidade de pares:", pares)
    print("Quantidade de ímpares:", impares)