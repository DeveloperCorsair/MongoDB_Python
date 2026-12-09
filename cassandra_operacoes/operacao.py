import json
import uuid
import hashlib

from decimal import Decimal
from datetime import date
from config.cassandra_database import session

# Gera um ID único para cada registro
def gerar_id():
    return str(uuid.uuid4())

# Recebe os endereços e converte a lista para JSON
def cadastrar_enderecos():
    end = []

    key = input("Deseja cadastrar um endereço? (S/N): ").upper()

    while key != "N":
        endereco = {
            "rua": input("Rua: "),
            "num": input("Número: "),
            "bairro": input("Bairro: "),
            "cidade": input("Cidade: "),
            "estado": input("Estado: "),
            "cep": input("CEP: ")
        }
        end.append(endereco)
        key = input("Deseja cadastrar outro endereço? (S/N): ").upper()

    return json.dumps(end)

# ========= INSERT USUÁRIO =========

def inserir_usuario():
    id = gerar_id()

    nome = input("Nome: ")
    sobrenome = input("Sobrenome: ")
    cpf = input("CPF: ")
    email = input("E-mail: ")
    senha = input("Senha: ")

    # Gera o hash da senha, mantendo o mesmo padrão do MongoDB
    senha_hash = hashlib.sha256(senha.encode()).hexdigest()

    end = cadastrar_enderecos()

    # Inicializa favoritos como uma lista vazia em formato JSON
    favoritos = json.dumps([])

    # %s indica onde os valores serão inseridos na consulta
    session.execute("""
        INSERT INTO usuario (
            id, nome, sobrenome, cpf, email, senha_hash, end, favoritos
        ) 
        VALUES(%s, %s, %s, %s, %s, %s, %s, %s)
    """, (
            id, nome, sobrenome, cpf, email, senha_hash, end, favoritos
    ))

    print("Usuário cadastrado com sucesso! ID: ", id)

# ========= INSERT VENDEDOR =========

def inserir_vendedor():
    id = gerar_id()

    nome = input("Nome: ")
    sobrenome = input("Sobrenome: ")
    cpf = input("CPF: ")

    end = cadastrar_enderecos()

    session.execute("""
        INSERT INTO vendedor (
            id, nome, sobrenome, cpf, end
        )
        VALUES (%s, %s, %s, %s, %s)
    """, (id, nome, sobrenome, cpf, end))

    print("Vendedor inserido com sucesso! ID:", id)

def inserir_produto():
    id = gerar_id()

    nome = input("Nome: ")
    valor = Decimal(input("Valor unitário: "))
    descricao = input("Descrição: ")
    marca = input("Marca: ")
    instrucoes = input("Instruções de uso: ")
    categoria = input("Categoria: ")
    estoque = int(input("Estoque: "))

    ativo = input("Produto ativo? (S/N): ").upper() == "S"

    session.execute("""
        INSERT INTO produto (
            id, nome, valor_unitario, descricao, marca,
            instrucoes_de_uso, categoria, estoque, ativo
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        id, nome, valor, descricao, marca,
        instrucoes, categoria, estoque, ativo
    ))

    print("Produto inserido com sucesso! ID:", id)


# ========= INSERT COMPRA =========

def inserir_compra():
    id = gerar_id()

    valor = Decimal(input("Valor: "))
    data_compra = date.fromisoformat(input("Data da compra: "))

    # Permite deixar a data de entrega vazia
    data_entrega = input("Data de entrega: ")

    if data_entrega:
        data_entrega = date.fromisoformat(data_entrega)
    else:
        data_entrega = None

    frete = Decimal(input("Frete: "))
    usuario_id = input("ID do usuario: ")
    produto_id = input("ID do produto: ")

    session.execute("""
        INSERT INTO compra (
            id, valor, data_compra, data_entrega, frete, usuario_id, produto_id
        ) VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        id, valor, data_compra, data_entrega,
        frete, usuario_id, produto_id
    ))

    print("Compra inserida com sucesso!")

def atualizar_usuario():
    id = input("ID do usuário: ")

    # Procura o usuário pelo ID
    usuario = session.execute(
        "SELECT * FROM usuario WHERE id = %s",
        (id,)
    ).one()

    if usuario is None:
        print("Usuário não encontrado!")
        return

    print("Usuário encontrado:", usuario.nome)

    # Coleta novos dados
    nome = input("Novo nome: ")
    sobrenome = input("Novo sobrenome: ")
    cpf = input("Novo CPF: ")

    # Atualiza somente os campos preenchidos
    if nome:
        session.execute(
            "UPDATE usuario set nome = %s WHERE id = %s",
            (nome, id)
        )

    if sobrenome:
        session.execute(
            "UPDATE usuario SET sobrenome = %s WHERE id = %s",
            (sobrenome, id)
        )

    if cpf:
        session.execute(
            "UPDATE usuario SET cpf = %s WHERE id = %s",
            (cpf, id)
        )

    print("Usuário atualizado com sucesso!")

def pesquisar_produto():
    nome = input("Nome do produto: ")

    # Pesquisa os produtos que possuem o nome informado 
    produtos = session.execute(
        "SELECT * FROM produto WHERE nome = %s",
        (nome,)
    )

    # Exibe os resultados encontrados
    encontrou = False

    for produto in produtos:
        encontrou = True
        print("\nID: ", produto.id)
        print("Nome:", produto.nome)
        print("Valor:", produto.valor_unitario)
        print("Estoque:", produto.estoque)

    if not encontrou:
        print("Não foi possível encontrar o produto.")

def excluir_compra():
    id = input("ID da compra: ")

    # Verifica se a compra existe
    compra = session.execute(
        "SELECT * FROM compra WHERE id = %s",
        (id,)
    ).one()

    if compra is None:
        print("Compra não encontrada.")
        return

    # Deleta a compra pelo ID
    session.execute(
        "DELETE FROM compra WHERE id = %s",
        (id,)
    )

    print("Compra excluída com sucesso!")