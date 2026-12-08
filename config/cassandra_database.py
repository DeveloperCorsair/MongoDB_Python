#python3 -m pip install cassandra-driver==3.30.1     (Python 3.10 a 3.14, NAO use o 3.15)
# O keyspace "mercadolivre" deve ser criado antes, pelo painel do Astra.

import os
from pathlib import Path
from dotenv import load_dotenv

from cassandra.cluster import Cluster
from cassandra.auth import PlainTextAuthProvider

load_dotenv()

# Localiza o .zip na raiz do projeto
caminho_zip = Path(__file__).resolve().parent.parent / "secure-connect-mercado-livre.zip"

# Configura a autenticação usando o Token
autenticacao = PlainTextAuthProvider("token", os.getenv("CASSANDRA_TOKEN"))

# Estabelece a conexão segura com o Astra DB usando o ZIP e o token
cluster = Cluster(cloud = {
    "secure_connect_bundle": str(caminho_zip)
    }, auth_provider=autenticacao)

# Objeto usado para executar comandos CQL (Cassandra Query Language)
session = cluster.connect("mercadolivre")