def atividade_25():
    a = float(input("Digite o primeiro segmento: "))
    b = float(input("Digite o segundo segmento: "))
    c = float(input("Digite o terceiro segmento: "))
    
    if a >= b + c:
        print("Não é possível formar um triângulo.")
    elif b >= a + c:
        print("Não é possível formar um triângulo.")
    elif c >= a + b:
        print("Não é possível formar um triângulo.")
    else:
        print("É possível formar um triângulo!")