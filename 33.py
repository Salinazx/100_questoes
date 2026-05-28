def atividade_33():
    valor_casa = float(input("Digite o valor da casa: "))
    salario = float(input("Digite o salário do comprador: "))
    anos = int(input("Em quantos anos vai pagar: "))
    
    meses = anos * 12
    prestacao = valor_casa / meses
    limite = salario * 0.30
    
    print(f"Valor da prestação mensal: R$ {prestacao:}")
    print(f"Limite permitido (30% do salário): R$ {limite:}")
    
    if prestacao <= limite:
        print("Empréstimo APROVADO.")
    else:
        print("Empréstimo NEGADO.")