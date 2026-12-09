import os
import certifi
from dotenv import load_dotenv
from neo4j import GraphDatabase

# Carrega as variáveis do arquivo .env
load_dotenv()

# Define os certificados confiáveis que serão utilizados pelo Python
os.environ["SSL_CERT_FILE"] = certifi.where()

# Cria a conexão com o Neo4j
driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(
        os.getenv("NEO4J_USERNAME"),
        os.getenv("NEO4J_PASSWORD")
    )
)

# Verifica se a conexão está funcionando
driver.verify_connectivity()

print("Conexão com o Neo4j realizada com sucesso!")