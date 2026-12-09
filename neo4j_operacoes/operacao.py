import json
import uuid
import hashlib

from decimal import Decimal
from config.neo4j_database import driver

# Gera um ID único para cada registro
def gerar_id():
    return str(uuid.uuid4())

# ========= INSERT ============
def inserir_usuario():
    id = gerar_id()

    nome = input("Nome: ")
    sobrenome = input("Sobreome: ")
    cpf = input("CPF: ")
    email = input("E-mail: ")
    senha = input("Senha: ")

    # Gera o hash da senha
    senha_hash = hashlib.sha256(senha.encode()).hexdigest()

    # Recebe os endereços e favoritos como listas
    enderecos = []
    favoritos = []

    # With faz com que a sessão seja encerrada automaticamente
    # quando terminarmos de utiliza-lá, mesmo que ocorra algum erro
    with driver.session() as session:
        session.run("""
           CREATE (:Usuario {
                id: $id,
                nome: $nome,
                sobrenome: $sobrenome,
                cpf: $cpf,
                email: $email,
                senha_hash: $senha_hash,
                enderecos: $enderecos,
                favoritos: $favoritos
           }) 
        """, 
            id=id, nome=nome, sobrenome=sobrenome, cpf=cpf, email=email,
            senha_hash=senha_hash, enderecos=enderecos, favoritos=favoritos
        )

    print("Usuário cadastrado com sucesso!")

def inserir_vendedor():
    id = gerar_id()

    nome = input("Nome: ")
    sobrenome = input("Sobreome: ")
    cpf = input("CPF: ")

    with driver.session() as session:
        session.run("""
            CREATE (:Vendedor {
                id: $id,
                nome: $nome,
                sobrenome: $sobrenome,
                cpf: $cpf
            })
        """, 
            id=id, nome=nome, sobrenome=sobrenome, cpf=cpf
        ) 

    print("Vendedor cadastrado com sucesso!")

def inserir_produto():
    id = gerar_id

    nome = input("Nome: ")
    valor = float(input("Valor unitário: "))
    descricao = input("Descrição: ")
    marca = input("Marca: ")
    instrucoes = input("Instruções de uso: ")
    categoria = input("Categoria: ")
    estoque = int(input("Estoque: "))
    ativo = input("Ativo? (S/N): ").upper() == "S"

    with driver.session() as session:
        session.run("""
        id: $id,
                nome: $nome,
                valor_unitario: $valor,
                descricao: $descricao,
                marca: $marca,
                instrucoes_de_uso: $instrucoes,
                categoria: $categoria,
                estoque: $estoque,
                ativo: $ativo
    """,
        id=id, nome=nome, valor=valor, descricao=descricao,
        marca=marca, instrucoes=instrucoes,
        categoria=categoria, estoque=estoque, ativo=ativo
    )

    print("Produto cadastrado com sucesso!")

def inserir_compra():
    id = gerar_id

    valor = input("Valor: ")
    data_compra = input("Data da compra: ")
    data_entrega = input("Data da entrega: ")
    frete = float(input("Frete: "))
    usuario_id = input("ID do usuário: ")
    produto_id = input("ID do produto: ")

    with driver.session() as session:
        session.run("""
            CREATE (:Compra {
                id: $id,
                valor: $valor,
                data_compra: $data_compra,
                data_entrega: $data_entrega,
                frete: $frete,
                usuario_id: $usuario_id,
                produto_id: $produto_id
    """,
        id=id, valor=valor, data_compra=data_compra, 
        data_entrega=data_entrega, frete=frete, 
        usuario_id=usuario_id, produto_id=produto_id
    )

    print("Compra cadastrada com sucesso!")

# ========= SEARCH =========

# Função auxiliar, assim não precisamos 
# reescrever o código várias vezes
def pesquisar(tipo):
    id = input("ID: do registro: ")

    # Abrindo a sessão de comunicação com Neo4j
    with driver.session() as session:

        """
        Math abre a procura de 'nós' de acordo com o padrão. Neste caso, usamos 'tipo' 
        para rotular o nó, onde esse nó deve ter o mesmo ID - que foi usado como parâmetro -
        digitado anteriormente no INPUT. Após isso, retorna o nó correspondente(n).
        """
        resultado = session.run(
            f"MATH (n{tipo} {{id: $id}}) RETURN n",
            id=id
        )

    # Single pega o único registro com o resultado da consulta
    registro = resultado.single()

    """
    Ao acessar o nó retornado pela consulta, o mesmo é convertido em um dicionário py.
    E, por fim, exibido na tela.
    """
    if registro:
        print(dict(registro["n"]))
    else:
        print("Registro não encontrado.")
