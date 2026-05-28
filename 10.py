def atividade_10():
    largura = float(input("Digite a largura da parede (em metros): "))
    altura = float(input("Digite a altura da parede (em metros): "))
    
    area = largura * altura
    tinta = area / 2
    
    print("Área a ser pintada:", area, "m²")
    print("Quantidade de tinta necessária:", tinta, "litros"