def atividade_22():
     if idade < 0:
            print("Ano de nascimento inválido. Você ainda não nasceu!")
        elif idade == 18:
            print('Você deve se alistar este ano!')
        elif idade < 18:
            faltam = 18 - idade
            ano_alistamento = ano_atual + faltam
            print(f"Faltam {faltam} ano(s) para o seu alistamento.")
            print(f"Seu alistamento será em {ano_alistamento}.")
        else:
            passaram = idade - 18
            ano_alistamento = ano_atual - passaram
            print(f"Você já deveria ter se alistado há {passaram} ano(s).")
            print(f"Seu alistamento foi em {ano_alistamento}.")