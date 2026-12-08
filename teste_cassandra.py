from config.cassandra_database import session

resultado = session.execute("SELECT release_version FROM system.local")

print("Conectado ao Cassandra!")
print(resultado.one())