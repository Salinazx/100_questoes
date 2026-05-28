def atividade_51():
    valor = float(input('Diga o valor: '))
    menor = valor
    maior = valor
    
    for i in range(7):
        valor = float(input('Diga o valor: '))
    
        if valor < menor:
            menor = valor
    
        if valor > maior:
            maior = valor
    
    print('Menor valor:', menor)
    print('Maior valor:', maior)