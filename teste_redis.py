import redis
from config.redis_database import con

try:
    con.ping()
    print("Conexão com Redis realizada com sucesso!")

    con.set("teste", "Mercado Livre")

    print(con.get("teste"))

except redis.RedisError as erro:
    print("Erro na conexão:", erro)