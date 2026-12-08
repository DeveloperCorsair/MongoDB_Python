import json
from bson import ObjectId
from config.database import db
from config.redis_database import conexao

colecao_produto = db["produto"]

def listar_chaves_redis():
    chaves = conexao.keys("produto:*")

    for chave in chaves:
        print(repr(chave))
        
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
    chave = "produto:" + produto["_id"]

    conexao.set(chave, json.dumps(produto)) #Transforma um obj. em uma string(JSON)

    # Remove o produto do MongoDB após salvar no Redis
    colecao_produto.delete_one({
        "_id": ObjectId(produto_id)
    })

    print('Produto transferido do MongoDB para o Redis com sucesso!')

def read_produto_redis():
    produto_id = input('ID do produto: ')

    chave = "produto: " + produto_id

    produto = conexao.get(chave)

    if produto:
        print(json.loads(produto))
    else:
        print('produto não encontrado no Redis.')

def update_produto_redis():
    produto_id = input('ID do produto: ')

    chave = "produto:" + produto_id

    produto = conexao.get(chave)

    if produto is None:
        print('Produto não encontrado no redis.')
        return

    produto = json.loads(produto) # Contrário do dumps, no caso ele converte um JSON para obj. python

    print('1 - Alterar nome')
    print('2 - Alterar valor')
    print('3 - Alterar estoque')

    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        produto["nome"] = input("Novo nome: ")

    elif opcao == '2':
        produto["valor"] = float(input("Novo valor: "))

    elif opcao == '3':
        produto["estoque"] = int(input("Novo estoque: "))

    else: 
        print("Opção inválida.")
        return

    conexao.set(chave, json.dumps(produto))

    print('Produto atualizado com sucesso!')

def delete_produto_redis():
    produto_id = input("ID do produto: ")

    chave = "produto: " + produto_id

    resultado = conexao.delete(chave)

    if resultado:
        print('Produto deletado do redis com sucesso!')
    else:
        print('Não foi possível excluir o produto.')

def create_produto_redis():
    produto_id = input("ID do produto: ")

    produto = {
        "id": produto_id,
        "nome": input("Nome: "),
        "valor": float(input("Valor: ")),
        "estoque": int(input("Estoque"))
    }

    chave = "produto: " + produto_id

    if conexao.exists(chave):
        print('Esse produto já existe no Redis.')
        return

    conexao.set(chave, json.dumps(produto))

    print('Produto adicionado no Redis com sucesso!')

def devolver_produto():
    produto_id = input('ID do produto: ')

    chave = "produto:" + produto_id

    produto = conexao.get(chave)

    if produto is None:
        print('Produto não encontrado no Redis.')
        return

    produto = json.loads(produto)

    produto["_id"] = ObjectId(produto["_id"])

    try:
        colecao_produto.insert_one(produto)

        # Remove do Redis somente ao inserir o produto no Mongo
        conexao.delete(chave)

        print('Produto devolvido com sucesso!')

    # Tratamento para capturar algum erro que aconteça dentro do "try"
    except Exception as erro:
        print("Erro ao devolver produto: ", erro)