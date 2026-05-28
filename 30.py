def atividade_30():
    a = float(input("Digite o primeiro lado: "))
    b = float(input("Digite o segundo lado: "))
    c = float(input("Digite o terceiro lado: "))
    
    if a >= b + c:
        print("Não forma triângulo")
    elif b >= a + c:
        print("Não forma triângulo")
    elif c >= a + b:
        print("Não forma triângulo")
    elif a == b == c:
        print("Equilátero")
    elif a == b:
        print("Isósceles")
    elif a == c:
        print("Isósceles")
    elif b == c:
        print("Isósceles")
    else:
        print("Escaleno")