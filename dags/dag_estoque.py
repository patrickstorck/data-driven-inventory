from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

# Importe das funções dos scripts
from coleta_bronze import conectar_mongodb, coletar_dados_tendencia
from processa_silver_gold import conectar_mongodb as conectar_db_processamento, processar_e_enriquecer_dados

# Define os argumentos padrão para a DAG
default_args = {
    'owner': 'airflow',
    'start_date': datetime(2025, 1, 1),
    'retries': 1,
}

# Define a DAG
with DAG(
    dag_id='pipeline_estoque_tendencias',
    default_args=default_args,
    description='Pipeline de coleta e processamento de dados para otimização de estoque',
    schedule_interval='@daily',
    catchup=False
) as dag:
    
    # Tarefa 1: Coletar os dados brutos (Camada Bronze)
    task_coleta = PythonOperator(
        task_id='coleta_tendencias_google',
        python_callable=coletar_dados_tendencia,
        op_kwargs={'collection': conectar_mongodb()}
    )
    
    # Tarefa 2: Processar e enriquecer os dados (Camada Silver e Gold)
    task_processamento = PythonOperator(
        task_id='processamento_e_enriquecimento',
        python_callable=processar_e_enriquecer_dados,
        op_kwargs={'db_bronze': conectar_db_processamento()[0], 'db_gold': conectar_db_processamento()[1]}
    )

    # Define a ordem de execução das tarefas
    task_coleta >> task_processamento