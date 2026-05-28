def atividade_19():
    nota_1 = float(input('Que nota você tirou no primeiro bimestre?'))
    nota_2 = float(input('Que nota você tirou no segundo bimestre?'))
    nota_1enota_2 = nota_1 + nota_2
    media = nota_1enota_2 / 2
    round (media,0)
    print(f'A media das suas notas no segundo e primeiro bimestre é {media}.')