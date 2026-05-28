def atividade_21():
    ano = int(input('O ano anterior tinha quantos dias?'))
    a = 365 * 1
    b = 366 * 1
    if a:
        print(f'O ano anterior não era um ano bissexto.')
    elif b:
        print(f'O ano anterior era um ano bissexto!')