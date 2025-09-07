from pymongo import MongoClient
from bson.objectid import ObjectId

MONGO_URI = "mongodb+srv://user-trabalho:125499@cluster0.r8ory8h.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

try:
    client = MongoClient(MONGO_URI)
    client.admin.command('ping')
    print("Conexão com o MongoDB estabelecida com sucesso!")
except Exception as e:
    print(f"Erro ao conectar com o MongoDB: {e}")
    exit()

db = client['trabalho_crud']
collection = db['usuarios']

def create_user(nome, idade, cidade):
    try:
        user_data = {
            "nome": nome,
            "idade": idade,
            "cidade": cidade
        }
        result = collection.insert_one(user_data)
        print(f"\nUsuário '{nome}' inserido com sucesso! ID: {result.inserted_id}")
        return result.inserted_id
    except Exception as e:
        print(f"Ocorreu um erro ao criar o usuário: {e}")
        return None

def read_user(user_id=None, nome=None):
    try:
        if user_id:
            query = {"_id": ObjectId(user_id)}
            user = collection.find_one(query)
            print(f"\nBuscando usuário com ID '{user_id}':")
            print(user)
            return user
        elif nome:
            query = {"nome": nome}
            users = collection.find(query)
            print(f"\nBuscando usuários com nome '{nome}':")
            user_list = list(users)
            for user in user_list:
                print(user)
            return user_list
        else:
            print("\nExibindo todos os usuários:")
            all_users = list(collection.find())
            for user in all_users:
                print(user)
            return all_users
    except Exception as e:
        print(f"Ocorreu um erro ao ler os usuários: {e}")
        return None

def update_user_age(user_id, nova_idade):
    try:
        query = {"_id": ObjectId(user_id)}
        new_values = {"$set": {"idade": nova_idade}}
        
        result = collection.update_one(query, new_values)
        
        if result.matched_count > 0:
            print(f"\nIdade do usuário com ID '{user_id}' atualizada para {nova_idade} com sucesso!")
        else:
            print(f"\nNenhum usuário encontrado com o ID '{user_id}'.")
        return result
    except Exception as e:
        print(f"Ocorreu um erro ao atualizar o usuário: {e}")
        return None

def delete_user(user_id):
    try:
        query = {"_id": ObjectId(user_id)}
        result = collection.delete_one(query)
        
        if result.deleted_count > 0:
            print(f"\nUsuário com ID '{user_id}' deletado com sucesso!")
        else:
            print(f"\nNenhum usuário encontrado com o ID '{user_id}'.")
        return result
    except Exception as e:
        print(f"Ocorreu um erro ao deletar o usuário: {e}")
        return None


if __name__ == "__main__":
    
    print("--- Iniciando Simulação CRUD ---")

    print("\nLimpando a coleção 'usuarios' para um novo começo...")
    collection.delete_many({})
    
    print("\n--- PASSO 1: CREATE ---")
    user_id_criado = create_user(nome="Carlos Silva", idade=30, cidade="Rio de Janeiro")
    
    if user_id_criado:
        print("\n--- PASSO 2: READ (após a criação) ---")
        read_user(user_id=user_id_criado)
        
        print("\n--- PASSO 3: UPDATE ---")
        update_user_age(user_id=user_id_criado, nova_idade=31)
        
        print("\n--- PASSO 4: READ (após a atualização) ---")
        read_user(user_id=user_id_criado)
        
        print("\n--- PASSO 5: DELETE ---")
        delete_user(user_id=user_id_criado)
        
        print("\n--- PASSO 6: READ (após a deleção) ---")
        read_user(user_id=user_id_criado)

    print("\n--- Simulação CRUD Finalizada ---")


    client.close()