# AI Feedback Analyser - Pipeline de Dados Inteligente

## 🧠 Sobre o Projeto
Este projeto implementa um **Pipeline de Dados (ETL)** focado em processamento de linguagem natural. O sistema ingere feedbacks de clientes, utiliza um **Agente de IA** para analisar o sentimento e armazena os dados enriquecidos em um banco de dados **NoSQL (MongoDB)**.

O objetivo é demonstrar a arquitetura ideal para armazenar dados não estruturados gerados por Inteligência Artificial.

### 🎯 Destaques Técnicos
* **Integração com IA:** Arquitetura modular pronta para conexão com LLMs. Atualmente roda com um *Mock Agent* para simulação de custos zero.
* **NoSQL (MongoDB):** Uso de banco orientado a documentos para flexibilidade de schema.
* **Python Clean Code:** Separação clara de responsabilidades (SOLID).

## 🛠 Tecnologias
* **Linguagem:** Python 3.10
* **Banco de Dados:** MongoDB (Driver Pymongo)
* **Conceitos:** ETL, AI Agents, Data Enrichment.

## 🚀 Como Executar
```bash
# Instale as dependências
pip install -r requirements.txt

# Execute o pipeline
python src/main.py