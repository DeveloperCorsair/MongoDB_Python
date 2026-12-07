import redis
import os
from dotenv import load_dotenv

# Lê o arquivo .env para acessar a chave do banco
load_dotenv()

# Armazena a chave dentro de outra váriavel
REDIS_HOST=os.getenv("REDIS_HOST")
REDIS_PORT=os.getenv("REDIS_PORT")
REDIS_USERNAME=os.getenv("REDIS_USERNAME")
REDIS_PASSWORD=os.getenv("PASSWORD_REDIS")

# Estabelece a conexão com o redis usando as credenciais do banco
conexao = redis.Redis(
            host=os.getenv("REDIS_HOST"),
            port=os.getenv("REDIS_PORT"),
            username=os.getenv("REDIS_USERNAME"),
            password=os.getenv("REDIS_PASSWORD")
            )

# Seta o usuário que irá logar com a conta redis
conexao.set('littlewhite@gmail.com', 'Little White')

print(conexao.get('littlewhite@gmail.com'))
