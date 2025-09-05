import pandas as pd
from pymongo import MongoClient

# --- Conexão com o MongoDB ---
def conectar_mongodb():
    try:
        client = MongoClient('mongodb://user:password@mongodb:27017/')
        db_bronze = client['tendencias_mercado']
        db_gold = client['gold_data']
        print("Conexão com o MongoDB bem-sucedida.")
        return db_bronze, db_gold
    except Exception as e:
        print(f"Erro ao conectar ao MongoDB: {e}")
        raise

# --- Processamento e Enriquecimento ---
def processar_e_enriquecer_dados(db_bronze, db_gold):
    collection_bronze = db_bronze['casaco_inverno']
    collection_gold = db_gold['estoque_analise']

    # --- Etapa 1: Carregar dados da Camada Bronze ---
    dados_brutos = list(collection_bronze.find({}))
    if not dados_brutos:
        print("Nenhum dado encontrado na Camada Bronze. Abortando.")
        return

    df = pd.DataFrame(dados_brutos)

    # --- Etapa 2: Limpeza e Padronização ---
    if '_id' in df.columns:
        df = df.drop(columns=['_id'])

    df.set_index('date', inplace=True)
    df.index = pd.to_datetime(df.index)

    df.drop_duplicates(inplace=True)
    df.sort_index(inplace=True)

    # --- Etapa 3: Enriquecimento e Geração de Métricas ---
    dados_referencia = {
        'codigo_produto': 'CAS001',
        'categoria': 'Vestuário',
        'preco_tabela_sugerido': 250.00,
        'localizacao': 'BR'
    }
    df['codigo_produto'] = dados_referencia['codigo_produto']
    df['categoria'] = dados_referencia['categoria']
    df['preco_tabela_sugerido'] = dados_referencia['preco_tabela_sugerido']
    df['localizacao'] = dados_referencia['localizacao']

    media_interesse = df['interesse_pesquisa'].mean()
    df['percentual_acima_da_media'] = (df['interesse_pesquisa'] - media_interesse) / media_interesse

    # --- Etapa 4: Salvar na Camada Gold ---
    registros_gold = df.reset_index().to_dict('records')
    collection_gold.delete_many({})
    collection_gold.insert_many(registros_gold)
    print(f"Total de {len(registros_gold)} documentos salvos na Camada Gold.")

if __name__ == '__main__':
    db_bronze, db_gold = conectar_mongodb()
    processar_e_enriquecer_dados(db_bronze, db_gold)