from bson import ObjectId
import hashlib
from config.database import db
from config.redis_database import conexao

colecao_usuario = db["usuario"]
colecao_produto = db["produto"]

# ========= USUÁRIO =========
def delete_usuario(id):
    myquery = {
        "_id": ObjectId(id)
        }
    
    documento = colecao_usuario.delete_one(myquery) # retorna um resultado com a quant. de documentos excluídos

    if documento.deleted_count > 0:
        print("Usuário deletado com sucesso!")
    else:
        print("Usuário não encontrado.")

def create_usuario():
    print("\nInserindo um novo usuário")
    nome = input("Nome: ")
    sobrenome = input("Sobrenome: ")
    cpf = input("CPF: ")
    email = input("E-mail: ")
    senha = input("Senha: ")

    # Atribui um hash na senha do usuário, uma camada de proteção a mais. 
    senha_hash = hashlib.sha256(senha.encode()).hexdigest()

    favoritos = []
    key = input("Deseja cadastrar um novo endereço? (S/N) \n").upper()
    end = []

    while (key != 'N'):
        rua = input("Rua: ")
        num = input("Número: ")
        bairro = input("Bairro: ")
        cidade = input("Cidade: ")
        estado = input("Estado: ")
        cep = input("CEP: ")
        endereco = {        #isso nao eh json, isso é chave-valor, eh um obj
            "rua":rua,
            "num": num,
            "bairro": bairro,
            "cidade": cidade,
            "estado": estado,
            "cep": cep
        }
        end.append(endereco) #estou inserindo na lista
        key = input("Deseja cadastrar um novo endereço? (S/N) \n")
    
    documento = { 
            "nome": nome, 
            "sobrenome": sobrenome, 
            "cpf": cpf,
            "email": email,
            "senha_hash": senha_hash, # Não devolve a senha, apenas o hash dela
            "end": end,
            "favoritos": favoritos
            }
    
    colecao = colecao_usuario.insert_one(documento)

    print("Documento inserido com ID ", colecao.inserted_id)

# ========= LOGIN ==========
def login_usuario():
    print("\nLogin")

    email = input("E-mail: ")
    senha = input("Senha: ")

    senha_hash = hashlib.sha256(senha.encode()).hexdigest()

    # Aqui transformamos a senha digitada no mesmo formato da que estava no cadastro
    usuario = colecao_usuario.find_one({
        "email": email,
        "senha_hash": senha_hash
    })

    if usuario is None:
        print("E-mail ou senhas incorretos!")
        return

    chave_sessao = "sessao: " + str(usuario["_id"])

    # Criamos uma chave identificadora para cada sessão, associando-a ao id do usuário
    conexao.set(chave_sessao, str(usuario["_id"]))
    conexao.expire(chave_sessao, 150) # Determina o tempo que a sessão do usuário ficará ativa (segundos)

    print("Login realizado com sucesso!")

    # Retorna a chave da sessão criada no Redis
    return chave_sessao

def read_usuario(nome): # lista todos os usuários ao ativar a função 
    print("Usuários existentes: ")

    if not nome:
        documento = colecao_usuario.find().sort("nome")
        for colecao in documento:
            print(colecao["nome"], colecao["cpf"])
    else:
        myquery = {"nome": nome}
        documento = colecao_usuario.find(myquery)
        
        for usuario in documento:
            print(usuario)

def update_usuario(id):
    # Procura o nome do usuário dentro da coleção
    myquery = {"_id": ObjectId(id)}
    documento = colecao_usuario.find_one(myquery)

    if documento is None:
        print("Usuário não encontrado")
        return
    
    print("Dados do usuário: ", documento)

    novos_dados = {}

    # Altera os dados do usuário
    nome = input("Mudar Nome: ")
    if nome:
        novos_dados["nome"] = nome

    sobrenome = input("Mudar Sobrenome: ")
    if len(sobrenome):
        novos_dados["sobrenome"] = sobrenome

    cpf = input("Mudar CPF: ")
    if len(cpf):
        novos_dados["cpf"] = cpf

    if novos_dados:
        colecao_usuario.update_one( 
        {"_id": ObjectId(id)},       # O _id do mongo é imutavél, então aqui estamos permitindo que o usuário
        {"$set": novos_dados}        # altere apenas as informações dele mesmo (documento)
        )
        print("Dados alterados com sucesso!")
    else:
        print("Nenhuma alteração foi realizada.")


# ========= FAVORITOS =========

def adicionar_favoritos(usuario_id, produto_id):
    usuario = colecao_usuario.find_one({"_id": ObjectId(usuario_id)})
    produto = colecao_produto.find_one({"_id": ObjectId(produto_id)})

    if usuario is None:
        print("Usuário não encontrado!")
        return

    if produto is None:
        print("Produto não encontrado!")
        return

    favorito = {
        "produto_id": produto["_id"],
        "nome": produto["nome"],
        "valor": produto["valor_unitario"],
    }

    resultado = colecao_usuario.update_one(
        {"_id": ObjectId(usuario_id)},
        {"$addToSet": {"favoritos": favorito}} # Adiciona um elemento ao "[]", mas não permite duplicatas
    )

    if resultado.modified_count > 0:
        print("Produto adicionado aos favoritos!")
    else:
        print("Esse produto já está em favoritos.")

def listar_favoritos(usuario_id):
    usuario = colecao_usuario.find_one({"_id": ObjectId(usuario_id)})
    
    if usuario is None:
        print("Usuário não encontrado!")
        return

    favoritos = usuario.get("favoritos", [])

    if not favoritos:
        print("Esse usuário não possui favoritos.")
        return

    #Retorna os produtos favoritos do usuário
    print("\nProdutos favoritos: ")

    for produto in favoritos:
        print("ID:", produto["produto_id"])
        print("Nome:", produto["nome"])
        print("Valor:", produto["valor"])
        print(produto)

def remover_favoritos(usuario_id, produto_id):
    resultado = colecao_usuario.update_one(
        {"_id": ObjectId(usuario_id)},
        {"$pull": {"favoritos": ObjectId(produto_id)}} # $pull = remove um elemento específico da lista
    )

    if resultado.matched_count == 0:
        print("Usuário não encontrado.")
    elif resultado.matched_count > 0:
        print("Produto removido dos favoritos!")
    else:
        ("Esse produto não estava nos favoritos.")