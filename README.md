# 📊 Data-Driven Inventory  
**Estratégia de Estoque Baseada em Análise de Mercado**

Este repositório contém o **Relatório do Projeto Aplicado** desenvolvido por **Patrick Storck** como requisito parcial para conclusão do curso de Pós-Graduação em **Engenharia e Arquitetura de Dados com IA** (XP Educação).

O projeto aborda a criação de uma **pipeline de dados orientada a tendências de mercado**, com o objetivo de otimizar a gestão de estoque no varejo de moda.  
A solução proposta combina coleta automatizada de dados (Google Trends), armazenamento em MongoDB, tratamento em múltiplas camadas (Bronze, Silver e Gold) e visualização em Jupyter Notebooks, evoluindo para orquestração com **Apache Airflow**.

---

## 📑 Estrutura do Repositório

```
.
├── dags/                             # Scripts Python usados na DAG do Airflow
│   ├── coleta_bronze.py              # Coleta de dados de tendências (Camada Bronze)
│   ├── processa_silver_gold.py       # Processamento e enriquecimento (Silver e Gold)
│   └── dag_estoque.py                # DAG do Apache Airflow
│
├── notebooks/                        # Notebooks Jupyter para exploração e análise
│   ├── pipeline_bronze.ipynb         # Coleta e ingestão de dados brutos
│   ├── pipeline_silver_gold.ipynb    # Limpeza, padronização e enriquecimento
│   └── analise_e_dashboards.ipynb    # Visualizações e dashboards finais
│
├── docker-compose.yml                # Orquestração dos serviços (MongoDB, Jupyter, Airflow, Postgres)
├── Dockerfile                        # Imagem customizada do Airflow com dependências
├── .gitignore                        # Arquivos/pastas ignorados no Git
├── Relatório do Projeto Aplicado - Patrick Storck.docx
├── Relatório do Projeto Aplicado - Patrick Storck.pdf
└── README.md                         # Este documento
```

---

## 🎯 Objetivo do Projeto

- Otimizar a **gestão de estoque** no varejo de moda.  
- Reduzir perdas financeiras com excesso de produtos parados.  
- Aumentar a disponibilidade de itens de alta demanda.  
- Fortalecer a cultura organizacional orientada a dados.  

---

## 🚀 Metodologia

O pipeline foi estruturado em três camadas:

1. **Camada Bronze (Raw Data)**  
   Coleta de dados brutos via API do Google Trends e armazenamento no MongoDB.  

2. **Camada Silver (Processed Data)**  
   Limpeza, padronização e integração com dados de referência (preço, categoria, etc.).  

3. **Camada Gold (Refined Data)**  
   Criação de métricas de valor, análises e visualizações no Jupyter Notebook.  

> A evolução natural do projeto contempla a automação completa da pipeline com **Apache Airflow** e integração com ferramentas de BI (Power BI, Tableau).  

---

## 🧪 Principais Resultados

- **25% de redução no excesso de estoque** em produtos sazonais (estimado).  
- **50% de aumento na disponibilidade** de itens de alta demanda.  
- Redução de **80% do esforço manual** em consultas e planilhas.  
- Criação de **dashboards e relatórios estratégicos** para apoiar decisões de compra.  

---

## 📚 Estrutura Acadêmica

O relatório segue a estrutura recomendada pela XP Educação, incluindo:

- **Resumo Executivo**  
- **Canvas do Projeto** (contexto, personas, hipóteses, justificativas)  
- **Área de Experimentação**  
- **Execução em Sprints** (com retrospectivas)  
- **Resultados e Próximos Passos**  

---

## 🛠️ Tecnologias Utilizadas

- **Python** (pandas, pytrends, pymongo, matplotlib, seaborn)  
- **MongoDB** (armazenamento de dados)  
- **Docker** (orquestração de ambientes)  
- **Jupyter Notebook** (exploração e análise de dados)  
- **Apache Airflow** (automação de pipeline – protótipo)  

---

## 📄 Licença

Este projeto é de caráter **acadêmico**.  
O código-fonte e os artefatos podem ser utilizados para fins de estudo e inspiração, mas não possuem garantias de produção.  

---

## 👤 Autor

**Patrick Storck**  
Pós-Graduação em Engenharia e Arquitetura de Dados com IA – XP Educação  
