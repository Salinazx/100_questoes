import importlib # Essa biblioteca acessa arquivos

while True:
    n = input("\nQual questão testar? (0 para sair): ")
    
    if n == '0': # Serve pra acabar com o loop
        break
    
    try:# Tenta executar o código abaixo sem dar erro
       
        modulo = importlib.import_module(f"questao_{n}") # Importa o arquivo da questão escolhida
        getattr(modulo, f"_{n}")() # Procura a função da questão e executa ela
        
    except Exception as erro:
        print(erro)