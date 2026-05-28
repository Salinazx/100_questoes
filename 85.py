def atividade_85():
    # Questão 85
    
    nomes = []
    sexos = []
    salarios = []
    
    for i in range(5):
        nome = input("Nome: ")
        sexo = input("Sexo (F/M): ")
        salario = float(input("Salario: "))
    
        nomes.append(nome)
        sexos.append(sexo)
        salarios.append(salario)
    
    print("Funcionarias com salario maior que 5000:")
    
    for i in range(5):
        if sexos[i] == "F" and salarios[i] > 5000:
            print(nomes[i], salarios[i])