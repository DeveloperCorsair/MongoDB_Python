from config.cassandra_database import session

# TABELA DE USUÁRIO
session.execute("""
    CREATE TABLE IF NOT EXISTS usuario (
        id text PRIMARY KEY,
        nome text,
        sobrenome text,
        cpf text,
        email text,
        senha_hash text,
        end text,
        favoritos text
    )
""")

# TABELA DE VENDEDORES
session.execute("""
    CREATE TABLE IF NOT EXISTS vendedor (
        id text PRIMARY KEY,
        nome text,
        sobrenome text,
        cpf text,
        end text
    )
""")

# TABELA DE PRODUTOS
session.execute("""
    CREATE TABLE IF NOT EXISTS produto (
        id text PRIMARY KEY,
        nome text,
        valor_unitario decimal,
        descricao text,
        marca text,
        instrucoes_de_uso text,
        categoria text,
        estoque int,
        ativo boolean
    );
""")

# TABELA DE COMPRAS
session.execute("""
    CREATE TABLE IF NOT EXISTS compra (
        id text PRIMARY KEY,
        nome text,
        valor decimal,
        data_compra date,
        data_entrega date,
        frete decimal,
        usuario_id text,
        produto_id text
    )
""")

# Permite que a consulta por qualquer coluna seja feita nas tabelas
session.execute("""
    CREATE INDEX IF NOT EXISTS indice_produto_nome
    ON produto (nome) 
""")

print("Tabelas criadas com sucesso!")