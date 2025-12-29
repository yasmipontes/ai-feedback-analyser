import random
import time
from datetime import datetime

class SentimentAgent:
    """
    Simula uma IA de análise de sentimentos.
    Design Pattern: Strategy (Fácil trocar por GPT-4 depois).
    """
    def __init__(self, model_version="gpt-mock-v2"):
        self.model_version = model_version

    def analyze(self, text):
        print(f"🤖 Agente IA analisando: '{text[:25]}...'")
        time.sleep(0.3) # Simula delay da API
        
        # Lógica simples baseada em palavras-chave
        text_lower = text.lower()
        if any(w in text_lower for w in ['lento', 'erro', 'ruim']):
            sentiment = "NEGATIVE"
        elif any(w in text_lower for w in ['excelente', 'rápido', 'bom']):
            sentiment = "POSITIVE"
        else:
            sentiment = "NEUTRAL"
            
        return {
            "sentiment": sentiment,
            "confidence": round(random.uniform(0.7, 0.99), 2),
            "processed_at": datetime.utcnow().isoformat()
        }