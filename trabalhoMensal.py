usuarios = [
    {"nome": "Administrador", "login": "admin", "senha": "1234"}
]
logado = False
usuario_logado = ""

while True:
    print("\033c", end="")
    print("#########################################")
    print("SISTEMA DE CADASTRO DE USUÁRIOS")
    print("#########################################\n")

    if not logado:
        print("===LOGIN===")
        login_digitado = input("Digite seu login: ")
        senha_digitada = input("Digite sua senha: ")

        usuario_encontrado = None
        for u in usuarios:
            if u["login"] == login_digitado:
                usuario_encontrado = u
                break

        if usuario_encontrado and usuario_encontrado["senha"] == senha_digitada:
            print(f"Login realizado com sucesso! Bem-vindo, {usuario_encontrado['nome']}!\n")
            input("ENTER para continuar...")
            logado = True
            usuario_logado = usuario_encontrado["login"]
        else:
            input("\nLogin ou senha incorretos! ENTER para tentar novamente.")

    else:
        print("===MENU PRINCIPAL===")
        print(f"Usuário logado: {usuario_logado}")
        print("1 - Inserir usuário")
        print("2 - Pesquisar usuário")
        print("3 - Remover usuário")
        print("4 - Listar todos os usuários")
        print("5 - Logout")
        print("6 - Encerrar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("\n--- INSERIR NOVO USUÁRIO ---")
            nome = input("Digite o nome do usuário: ")
            login = input("Digite o login do usuário: ")
            senha = input("Digite a senha do usuário: ")

            login_existe = False
            for u in usuarios:
                if u["login"] == login:
                    login_existe = True
                    break

            if nome == "":
                print("O nome não pode estar vazio!")
            elif login_existe:
                print("Este login já está cadastrado!")
            elif len(senha) < 4:
                print("A senha deve ter pelo menos 4 dígitos!")
            else:
                novo_usuario = {"nome": nome, "login": login, "senha": senha}
                usuarios.append(novo_usuario)
                print(f"Usuário '{nome}' cadastrado com sucesso!")

            input("\nENTER para continuar...")

        elif opcao == "2":
            print("\n--- PESQUISAR USUÁRIO ---")
            busca = input("Digite o login do usuário que procura: ")

            usuario_encontrado = None
            for u in usuarios:
                if u["login"] == busca:
                    usuario_encontrado = u
                    break

            if usuario_encontrado:
                print(f"Usuário encontrado!")
                print(f"Nome: {usuario_encontrado['nome']}")
                print(f"Login: {usuario_encontrado['login']}")
            else:
                print("Usuário não encontrado.")

            input("\nENTER para continuar...")

        elif opcao == "3":
            print("\n--- REMOVER USUÁRIO ---")
            remocao = input("Digite o login do usuário que deseja remover: ")

            if remocao == "admin":
                print("Não é permitido remover o usuário administrador!")
            else:
                usuario_para_remover = None
                for u in usuarios:
                    if u["login"] == remocao:
                        usuario_para_remover = u
                        break

                if usuario_para_remover:
                    usuarios.remove(usuario_para_remover)
                    print(f"Usuário com login '{remocao}' removido com sucesso!")
                else:
                    print("Usuário não encontrado.")

            input("\nENTER para continuar...")

        elif opcao == "4":
            print("\n--- LISTA DE USUÁRIOS CADASTRADOS ---")
            for i, u in enumerate(usuarios, start=1):
                print(f"{i} - Login: {u['login']} | Nome: {u['nome']}")

            input("\nENTER para continuar...")

        elif opcao == "5":
            print("Fazendo logout...")
            input("ENTER para voltar para o login.")
            usuario_logado = ""
            logado = False

        elif opcao == "6":
            print("Encerrando o sistema... Até logo!")
            break

        else:
            input("Opção inválida! ENTER para continuar...")
