# Acervo começa vazio
acervo = []

while True:
    print("\n--- MENU BIBLIOTECA ---")
    print("1 - Cadastrar")
    print("2 - Consultar")
    print("3 - Listar")
    print("0 - Sair")
    
    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        # Cadastrar
        titulo = input("Titulo: ")
        autor = input("Autor: ")
        ano = int(input("Ano: "))  # int() no ano
        
        livro = {
            "titulo": titulo,
            "autor": autor,
            "ano": ano
        }
        
        acervo.append(livro)
        print("Livro cadastrado.")

    elif opcao == "2":
        # Consultar
        procurado = input("Titulo: ")
        encontrado = None

        for livro in acervo:
            if livro["titulo"] == procurado:
                encontrado = livro
                break

        if encontrado:
            # .get() ao mostrar o ano para nao quebrar se a chave faltar
            ano_livro = encontrado.get("ano", "desconhecido")
            print(f'Autor: {encontrado["autor"]} | Ano: {ano_livro}')
        else:
            print("Nao esta no acervo.")

    elif opcao == "3":
        # Listar
        if len(acervo) == 0:
            print("Acervo vazio.")
        else:
            for livro in acervo:
                ano_livro = livro.get("ano", "desconhecido")
                print(f'{livro["titulo"]} ({ano_livro}) - {livro["autor"]}')
            
            print(f"Total: {len(acervo)} livros.")

    elif opcao == "0":
        # Sair
        print("Saindo do sistema...")
        break

    else:
        # Opção inválida: avisa e mostra o menu de novo sem quebrar
        print("Opcao invalida. Tente novamente.")



# Respostas da Parte 4 

# 1. Nada impede de criar sem a chave 'ano'.
# 2. Nada impede, pois Python aceita qualquer tipo de dado em um dicionario.
# 3. Em todos os lugares onde os dicionarios de livros sao criados e lidos.