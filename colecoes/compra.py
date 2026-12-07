from bson import ObjectId
from config.database import db

colecao_compra = db["compra"]

# CRUD COMPRA
def delete_compra(id):
    myquery = {"_id": ObjectId(id)}

    documento = colecao_compra.delete_one(myquery)

    if documento.deleted_count:
        print('Compra deletada com sucesso!')
    else:
        print('Não foi possível deletar a compra.')

def create_compra ():
    valor = float(input("Qual o valor da compra? "))
    data_compra = input("Qual a data da compra? ")
    data_entrega = input("Qual o data da entrega? ")
    frete = float(input("Qual o valor do frete da compra? "))
    usuario_id = input("ID do usuário: ")
    produto_id = input("ID do produto: ")
    documento = {
        "valor": valor,
        "data_compra": data_compra,
        "data_entrega": data_entrega,
        "frete": frete,
        "usuario_id": ObjectId(usuario_id),
        "produto_id": ObjectId(produto_id)
    }

    colecao = colecao_compra.insert_one(documento)

    print("Sua compra foi cadastrada com sucesso!", colecao.inserted_id)

def read_compra(usuario_id):
    print('\n Aqui estão todas as compras do seu usuário: ')

    if not usuario_id:
        documento = colecao_compra.find()
    else:
        myquery = {"usuario_id": ObjectId(usuario_id)}
        documento = colecao_compra.find(myquery)

    for compra in documento:
        print(compra)

def update_compra(id):
    documento =  colecao_compra.find_one({"_id": ObjectId(id)})

    if documento is None:
        print('Não foi possível encontrar nenhuma compra.')
        return

    novos_dados = {}

    valor = input('Mudar o valor: ')
    if valor:
        novos_dados = ['valor']

    data_compra = input('Mudar data da compra: ')
    if data_compra:
        novos_dados = ['data_compra']

    data_entrega = input('Mudar data de entrega: ')
    if data_entrega:
        novos_dados = ['data_entrega']

    frete = input('Mudar frete: ')
    if frete:
        novos_dados = ['frete']

    if novos_dados:
        colecao_compra.update_one(
            {"_id": ObjectId(id)},
            {"$set": novos_dados}
        )
        print('Dados da compra atualizado com sucesso!')
    else:
        print('Não foi possível atualizar os dados da compra.')