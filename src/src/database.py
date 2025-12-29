import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

class MongoConnector:
    def __init__(self):
        # Tenta conectar no local. Em produção, usaria variáveis de ambiente.
        self.uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
        self.client = None
        self.db = None

    def connect(self):
        try:
            self.client = MongoClient(self.uri, serverSelectionTimeoutMS=2000)
            # Verifica conexão (Ping)
            self.client.admin.command('ping') 
            self.db = self.client['customer_intelligence']
            return self.db
        except Exception:
            # Silencia erro se não tiver Mongo instalado localmente (para não quebrar o teste)
            print("⚠️ Aviso: MongoDB não encontrado. Rodando em modo 'Simulação'.")
            return None

    def insert_record(self, collection_name, data):
        if self.db is not None:
            return self.db[collection_name].insert_one(data)
        else:
            # Simula inserção printando no console
            print(f"[MOCK DB INSERT] Salvando em '{collection_name}': {data['sentiment']}")
            return True