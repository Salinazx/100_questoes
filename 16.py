def atividade_16():
    print('Olá, você gostaria de participar de uma pesquisa sobre o dano que o cigarro causa? Se sim responda as seguintes perguntas:')
    anos_fumando = int(input('Você fuma a quantos anos?'))
    cigarros_por_dia = int(input('Em media você fuma quantos cigarros por dia?'))
    dias_fumando = anos_fumando * 365
    
    minutos_perdidos_por_dia = cigarros_por_dia * 10
    
    minutos_perdidos_ao_longo_da_vida = dias_fumando * cigarros_por_dia
    dias_perdidos_ao_longo_da_vida = minutos_perdidos_ao_longo_da_vida / 1440
    dias_perdidos_ao_longo_da_vida_arredondado = round(dias_perdidos_ao_longo_da_vida)
    print(f'{dias_perdidos_ao_longo_da_vida_arredondado}')