def atividade_27():
    #Questão 27
    nota1 = float(input('Qual foi sua nota no primeiro bimestre?'))
    nota2 = float(input('Qual foi sua nota no segundo bimestre?'))
    media = (nota1 + nota2) / 2
    if media < 4.9 :
        print(f'Media do aluno:{media}.')
        print('REPROVADO!')
    elif media < 7 :
        print(f'Nota do aluno:{media}.')
        print('RECUPERAÇÃO!')
    else:
        print(f'Nota do aluno:{media}.')
        print('APROVADO!')