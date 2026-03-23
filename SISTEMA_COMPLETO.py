# Lista que vai armazenar todas as pessoas cadastradas
pessoas = []  # lista vazia (nosso "banco de dados")

while True:  # loop infinito → o programa só para quando usar break

    print('\n--- MENU ---')  # mostra o título do menu (\n pula linha)
    print('1 - Cadastrar pessoa')  # opção 1
    print('2 - Listar pessoas')  # opção 2
    print('3 - Buscar pessoa')  # opção 3
    print('4 - Remover pessoa')  # opção 4
    print('5 - Mostrar quantidade')  # opção 5
    print('0 - Sair')  # opção para encerrar

    opcao = input('Escolha uma opção: ')
    # input() recebe o que o usuário digitar (sempre como texto)

    if opcao == '0':  # verifica se o usuário quer sair
        print('Encerrando sistema...')  # mensagem de saída
        break  # sai do loop (encerra o programa)

    # =========================
    # CADASTRAR
    # =========================
    elif opcao == '1':  # se escolher cadastrar
        nome = input('Nome: ')  # pede o nome
        idade = int(input('Idade: '))
        # input pega texto → int converte para número inteiro

        pessoa = {  # cria um dicionário (estrutura de dados)
            "nome": nome,  # chave "nome" recebe valor digitado
            "idade": idade  # chave "idade" recebe valor digitado
        }

        pessoas.append(pessoa)
        # adiciona o dicionário dentro da lista "pessoas"

        print('Pessoa cadastrada com sucesso!')  # confirmação

    # =========================
    # LISTAR
    # =========================
    elif opcao == '2':  # se escolher listar
        if len(pessoas) == 0:
            # len() conta quantos itens tem na lista
            print('Nenhuma pessoa cadastrada.')  # lista vazia
        else:
            for p in pessoas:
                # percorre cada pessoa dentro da lista
                print(f'Nome: {p["nome"]} | Idade: {p["idade"]}')
                # f-string mostra os dados do dicionário

    # =========================
    # BUSCAR
    # =========================
    elif opcao == '3':  # se escolher buscar
        nome_busca = input('Digite o nome para buscar: ')
        # nome que o usuário quer procurar

        encontrado = False
        # variável de controle → começa como falso

        for p in pessoas:  # percorre a lista
            if p["nome"].lower() == nome_busca.lower():
                # compara nomes ignorando maiúsculas/minúsculas

                print(f'Encontrado: {p["nome"]} | Idade: {p["idade"]}')
                encontrado = True  # marca que encontrou

        if not encontrado:
            # se continuar falso → não encontrou
            print('Pessoa não encontrada.')

    # =========================
    # REMOVER
    # =========================
    elif opcao == '4':  # se escolher remover
        nome_remover = input('Digite o nome para remover: ')
        # pede o nome

        for p in pessoas:  # percorre a lista
            if p["nome"].lower() == nome_remover.lower():
                # compara nomes

                pessoas.remove(p)
                # remove a pessoa da lista

                print('Pessoa removida com sucesso!')  # confirmação
                break  # para o loop após remover

        else:
            # esse else pertence ao for (não ao if)
            # só executa se o loop terminar sem encontrar ninguém
            print('Pessoa não encontrada.')

    # =========================
    # QUANTIDADE
    # =========================
    elif opcao == '5':
        print(f'Total de pessoas cadastradas: {len(pessoas)}')
        # len() mostra quantos itens tem na lista

    # =========================
    # OPÇÃO INVÁLIDA
    # =========================
    else:
        print('Opção inválida!')
        # caso o usuário digite algo diferente