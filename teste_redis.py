import redis
from config.redis_database import conexao

try:
    conexao.ping()
    print("Conexão com Redis realizada com sucesso!")

    conexao.set("teste", "Mercado Livre")

    print(conexao.get("teste"))

except redis.RedisError as erro:
    print("Erro na conexão:", erro)