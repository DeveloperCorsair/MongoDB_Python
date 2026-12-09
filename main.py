from config.redis_database import conexao
from config.cassandra_database import session

# Importando as funções dos CRUDs
from colecoes.usuario import (
    create_usuario,
    login_usuario,
    read_usuario,
    update_usuario,
    delete_usuario,
    adicionar_favoritos,
    listar_favoritos,
    remover_favoritos
)
from colecoes.produto import (
    create_produto,
    read_produto,
    update_produto,
    delete_produto
)
from colecoes.vendedor import (
    create_vendedor,
    read_vendedor,
    update_vendedor,
    delete_vendedor
)
from colecoes.compra import (
    create_compra,
    read_compra,
    update_compra,
    delete_compra
)

from redis_operacoes.itens import (
    transferir_produto,
    read_produto_redis,
    update_produto_redis,
    delete_produto_redis,
    create_produto_redis,
    devolver_produto
)

from cassandra_operacoes.operacao import (
    inserir_usuario,
    inserir_vendedor,
    inserir_produto,
    inserir_compra,
    atualizar_usuario,
    pesquisar_produto,
    excluir_compra
)

from neo4j_operacoes.operacao import (
    inserir_usuario,
    inserir_vendedor,
    inserir_produto,
    inserir_compra,
    pesquisar
)

# Nesta parte tornamos obrigatório o login para acessar a aplicação
sessao = None

while sessao is None:
    sessao = login_usuario()

# Menu principal
while True:
    # Tratamento para caso seja feito o logout, daí ele pede as credenciais novamente
    if sessao is None or not conexao.exists(sessao):
        print("\nSua sessão expirou. Faça o login novamente.")
        sessao = None

        # Aqui repete o while por causa do expire, ao ser ativado o usuário
        # tem sua sessão interrompida e deve fazer login novamente
        while sessao is None:
            sessao = login_usuario()

    print("\n MENU PRINCIPAL ")
    print("1 - CRUD Usuário")
    print("2 - CRUD Vendedor")
    print("3 - CRUD Produto")
    print("4 - CRUD Compra")
    print("5 - CRUD Favorito")
    print("6 - Operações Redis")
    print("7 - Operações Cassandra")
    print("8 - Operações NEO4J")
    print("L - Logout")
    print("S - Encerrar aplicação")

    key = input("Digite a opção desejada? \n").upper()

    # USUÁRIO
    if (key == '1'):
        while True:
            print("\n Menu do Usuário ")
            print("1 - Create Usuário")
            print("2 - Read Usuário")
            print("3 - Update Usuário")
            print("4 - Delete Usuário")
            print("V - Voltar")

            sub = input("Digite a opção desejada? \n").upper()

            if (sub == '1'):
                create_usuario()
                
            elif (sub == '2'):
                nome = input("Read usuário, deseja algum nome especifico? ")
                read_usuario(nome)
            
            elif (sub == '3'):
                id = input("ID do usuário que deseja atualizar: ")
                update_usuario(id)

            elif (sub == '4'):
                id = input("ID do usuário que deseja deletar: ")
                delete_usuario(id)

            elif (sub == 'V'):
                break

            else:
                print('Opção inválida')

    # VENDEDOR
    elif (key == '2'):
        while True:
            print("\n Menu do Vendedor ")
            print("1 - Create Vendedor")
            print("2 - Read Vendedor")
            print("3 - Update Vendedor")
            print("4 - Delete Vendedor")
            print("V - Voltar")
    
            sub = input("Digite a opção desejada? \n").upper()
    
            if (sub == '1'):
                create_vendedor()
    
            elif (sub == '2'):
                nome = input("Read vendedor, deseja algum nome especifico? ")
                read_vendedor(nome)
    
            elif (sub == '3'):
                id = input("ID do vendedor que deseja atualizar: ")
                update_vendedor(id)
    
            elif (sub == '4'):
                id = input("ID do vendedor que deseja deletar: ")
                delete_vendedor(id)
    
            elif (sub == 'V'):
                break
    
            else:
                print('Opção inválida')

    # PRODUTO
    elif (key == '3'):
            while True:
                print("\n Menu do Produto ")
                print("1 - Create Produto")
                print("2 - Read Produto")
                print("3 - Update Produto")
                print("4 - Delete Produto")
                print("V - Voltar")

                sub = input("Digite a opção desejada? \n").upper()
                
                if (sub == '1'):
                    create_produto()
                    
                elif (sub == '2'):
                    nome = input("Read produto, deseja algum nome especifico? ")
                    read_produto(nome)
                
                elif (sub == '3'):
                    id = input("ID do produto que deseja atualizar: ")
                    update_produto(id)
        
                elif (sub == '4'):
                    id = input("ID do produto que deseja deletar: ")
                    delete_produto(id)

                elif (sub == 'V'):
                    break

                else:
                    print("Opção inválida")

    # COMPRA
    elif (key == '4'):
            while True:
                print("\n Menu do Compra ")
                print("1 - Create Compra")
                print("2 - Read Compra")
                print("3 - Update Compra")
                print("4 - Delete Compra")
                print("V - Voltar")

                sub = input("Digite a opção desejada? \n").upper()

                if (sub == '1'):
                    create_compra()
                    
                elif (sub == '2'):
                    nome = input("Read compra, deseja algum nome especifico? ")
                    read_compra(nome)
                
                elif (sub == '3'):
                    id = input("ID do compra que deseja atualizar: ")
                    update_compra(id)
        
                elif (sub == '4'):
                    id = input("ID do compra que deseja deletar: ")
                    delete_compra(id)

                elif (sub == 'V'):
                    break

                else:
                    print("Opção inválida")

    # FAVORITOS
    elif (key == '5'):
        while True:
            print("\nMenu de favoritos")
            print("1 - Adicionar favorito")
            print("2 - Listar favorito")
            print("3 - Remover favorito")
            print("V - Voltar")

            sub = input("Escolha a opção desejada: ").upper()

            if (sub == '1'):
                usuario_id = input("ID do usuário: ")
                produto_id = input("ID do produto: ")
                adicionar_favoritos(usuario_id, produto_id)

            elif (sub == '2'):
                usuario_id = input("ID do usuário: ")
                listar_favoritos(usuario_id)

            elif (sub == '3'):
                usuario_id = input("ID do usuário: ")
                produto_id = input("ID do produto: ")
                remover_favoritos(usuario_id, produto_id)

            elif (sub == 'V'):
                break 

            else:
                print("Opção inválida!")

    # MENU REDIS
    elif (key == '6'):
        while True:
            print("\n========== MENU REDIS ==========")
            print("1 - Transferir produto do MongoDB")
            print("2 - Create produto")
            print("3 - Read produto")
            print("4 - Update produto")
            print("5 - Delete produto")
            print("6 - Devolver produto ao MongoDB")
            print("V - Voltar")

            sub = input("Escolha uma opção: ").upper()

            if sub == '1':
                """Aqui serve para a transferência de 2 produtos/itens
                for range 2, neste caso, atua como '0' e '1' (que são os prod.)
                i + 1 está incrementando a trans. de cada item, um por vez.
                Quando bater 2 de 2, encerra o for pois a trans. foi um sucesso."""
                for i in range(2):
                    print(f"\nTransferência {i + 1} de 2")
                    transferir_produto()

            elif sub == '2':
                create_produto_redis()

            elif sub == '3':
                read_produto_redis()

            elif sub == '4':
                update_produto_redis()

            elif sub == '5':
                delete_produto_redis()

            elif sub == '6':
                devolver_produto()
                
            elif sub == "V":
                break

    # MENU CASSANDRA
    elif (key == '7'):
        while True:
            print("\n========== MENU CASSANDRA ==========")
            print("1 - Inserir usuário")
            print("2 - Inserir vendedor")
            print("3 - Inserir produto")
            print("4 - Inserir compra")
            print("5 - Atualizar usuário")
            print("6 - Pesquisar produto")
            print("7 - Excluir compra")
            print("V - Voltar")

            opcao = input("Escolha uma opção: ").upper()

            if opcao == "1":
                inserir_usuario()
            elif opcao == "2":
                inserir_vendedor()
            elif opcao == "3":
                inserir_produto()
            elif opcao == "4":
                inserir_compra()
            elif opcao == "5":
                atualizar_usuario()
            elif opcao == "6":
                pesquisar_produto()
            elif opcao == "7":
                excluir_compra()
            elif opcao == "V":
                break
            else:
                ("Opção inválida!")

    elif (key == '8'):
            while True:
                print("\n========== MENU NEO4J ==========")
                print("1 - Inserir usuário")
                print("2 - Inserir vendedor")
                print("3 - Inserir produto")
                print("4 - Inserir compra")
                print("5 - Pesquisar usuário")
                print("6 - Pesquisar vendedor")
                print("6 - Pesquisar produto")
                print("6 - Pesquisar compra")
                print("V - Voltar")
    
                opcao = input("Escolha uma opção: ").upper()
    
                if opcao == "1":
                    inserir_usuario()
                elif opcao == "2":
                    inserir_vendedor()
                elif opcao == "3":
                    inserir_produto()
                elif opcao == "4":
                    inserir_compra()
                elif opcao == "5":
                    pesquisar("Usuario")
                elif opcao == "6":
                    pesquisar("Vendedor")
                elif opcao == "7":
                    pesquisar("Produto")
                elif opcao == "7":
                    pesquisar("Compra")
                elif opcao == "V":
                    break
                else:
                    ("Opção inválida!")

    # SAINDO DA APLICAÇÃO
    elif (key == 'L'):
        print("\n Logout realizado com sucesso!")
        sessao = None

        # SAINDO DA APLICAÇÃO
    elif (key == 'S'):
        print("\n Encerrando a aplicação.")
        break

    else:
        print("\n Opção inválida")