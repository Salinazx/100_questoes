def atividade_82():
    # Questão 82
    
    notas = []
    
    for i in range(10):
        nota = float(input("Digite a nota do aluno: "))
        notas.append(nota)
    
    media = sum(notas) / 10
    
    acima_media = 0
    for i in range(10):
        if notas[i] > media:
            acima_media = acima_media + 1
    
    maior_nota = max(notas)
    
    pos_maior = []
    
    for i in range(10):
        if notas[i] == maior_nota:
            pos_maior.append(i)
    
    print("RESULTADOS")
    print("Media da turma:", media)
    print("Alunos acima da media:", acima_media)
    print("Maior nota:", maior_nota)
    print("Posicoes da maior nota:", pos_maior)