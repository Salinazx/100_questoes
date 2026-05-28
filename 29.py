def atividade_29():
    nome = input("Digite o nome do funcionário: ")
    salario = float(input("Digite o salário atual: "))
    anos = int(input("Quantos anos trabalha na empresa? "))
    
    if anos <= 3:
        aumento = 0.03
    elif anos < 10:
        aumento = 0.125
    else:
        aumento = 0.20
    
    novo_salario = salario * (1 + aumento)
    
    print(f"\nFuncionário: {nome}")
    print(f"Salário atual: R$ {salario:.2f}")
    print(f"Tempo de empresa: {anos} anos")
    print(f"Aumento aplicado: {aumento * 100}%")
    print(f"Novo salário: R$ {novo_salario:.2f}")