def atividade_23():
    nome = input("Digite o nome do cliente: ")
    sexo = input("Digite o sexo (M/F): ")
    valor = float(input("Digite o valor da compra: "))
    
    if sexo == "F":
        desconto = 0.13
    elif sexo == "M":
        desconto = 0.05
    else:
        desconto = 0
        print("Sexo inválido, nenhum desconto aplicado.")
    
    valor_final = valor * (1 - desconto)
    
    print(f"Cliente: {nome}")
    print(f"Valor da compra: R$ {valor:.2f}")
    print(f"Desconto aplicado: {desconto * 100:.0f}%")
    print(f"Valor final: R$ {valor_final:.2f}")