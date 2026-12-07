import json
from bson import ObjectId
from config.database import db
from config.redis_database import conexao

colecao_produto = db["produto"]

def transferir_produto():
    produto_id = input('ID do produto: ')

    # Pesquisa e retorna um documento dentro de uma coleção (produto)
    produto = colecao_produto.find_one({ 
        "_id": ObjectId(produto_id)
    })

    if produto is None:
        print('Produto não encontrado no MongoDB.')
        return

    # Converte o ObjectID para string
    produto["_id"] = str(produto["_id"])

    # Cria a chave do redis e salva o produto no mesmo
    chave = "produto: " + produto["_id"]

    conexao.set(chave, json.dumps(produto)) #Transforma um obj. em uma string(JSON)

    # Remove o produto do MongoDB após salvar no Redis
    colecao_produto.delete_one({
        "_id": ObjectId(produto_id)
    })

    print('Produto transferido do MongoDB para o Redis com sucesso!')