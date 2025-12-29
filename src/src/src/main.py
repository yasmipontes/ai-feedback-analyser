from database import MongoConnector
from agent import SentimentAgent

def run_pipeline():
    # 1. Configuração
    mongo = MongoConnector()
    mongo.connect()
    ai_agent = SentimentAgent()

    # 2. Dados de Entrada (Feedbacks)
    raw_data = [
        {"id": 1, "text": "O sistema está muito lento, travou tudo."},
        {"id": 2, "text": "Adorei a nova interface, ficou excelente!"},
        {"id": 3, "text": "Não achei o botão de download."}
    ]

    print("🚀 Iniciando Pipeline ETL...\n")

    # 3. Processamento
    for item in raw_data:
        # Transformação (IA)
        analysis = ai_agent.analyze(item['text'])
        
        # Enriquecimento
        document = {**item, "ai_metrics": analysis}
        
        # Carga (Load)
        mongo.insert_record("processed_feedback", document)

    print("\n🏁 Processamento finalizado.")

if __name__ == "__main__":
    run_pipeline()