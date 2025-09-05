import pandas as pd
from pytrends.request import TrendReq
from pymongo import MongoClient
from datetime import datetime

# --- Conexão com o MongoDB ---
def conectar_mongodb():
    try:
        client = MongoClient('mongodb://user:password@mongodb:27017/')
        db = client['tendencias_mercado']
        collection = db['casaco_inverno']
        print("Conexão com o MongoDB bem-sucedida.")
        return collection
    except Exception as e:
        print(f"Erro ao conectar ao MongoDB: {e}")
        raise

# --- Coleta de dados do Google Trends ---
def coletar_dados_tendencia(collection):
    pytrends = TrendReq(hl='pt-BR', tz=360) 
    keywords = ["casaco de inverno"]
    timeframe = '2022-01-01 2024-12-31'
    pytrends.build_payload(keywords, cat=0, timeframe=timeframe, geo='BR')
    data = pytrends.interest_over_time()

    if not data.empty:
        if 'isPartial' in data.columns:
            data = data.drop(columns=['isPartial'])
        data['data_coleta'] = datetime.now()
        data.rename(columns={'casaco de inverno': 'interesse_pesquisa'}, inplace=True)
        records = data.reset_index().to_dict('records')

        collection.insert_many(records)
        print(f"Total de {len(records)} documentos inseridos no MongoDB.")
    else:
        print("Nenhum dado encontrado.")

if __name__ == '__main__':
    collection = conectar_mongodb()
    coletar_dados_tendencia(collection)