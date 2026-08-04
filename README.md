# GovInsight AI

![Capa do GovInsight AI](docs/cover.svg)

[![Python](https://img.shields.io/badge/Python-ETL-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Tests](https://img.shields.io/badge/Testes-unittest-2E8B57)](#testes-automatizados)

Projeto de portfolio em Engenharia de Dados, Analise de Dados e IA aplicada a transparencia publica. O objetivo foi transformar dados publicos do Portal da Transparencia em uma base analitica estruturada, carregar os dados em SQLite e construir uma aplicacao em Streamlit para analisar despesas, contratos, fornecedores, anomalias, documentos e relatorios executivos.

## Visao geral

Este projeto simula um fluxo completo de dados, saindo de arquivos CSV e consultas de API ate uma aplicacao analitica utilizavel. A proposta e mostrar dominio pratico de:

- coleta automatizada de dados publicos via API;
- limpeza e padronizacao de dados com Python e pandas;
- modelagem local em SQLite;
- validacoes de qualidade e consistencia;
- criacao de dashboard em Streamlit e Plotly;
- analise de despesas publicas, contratos e fornecedores;
- deteccao de anomalias com IQR;
- consulta a documentos com RAG inicial;
- geracao de relatorio PDF;
- agente analista deterministico para gerar insights.

## Problema de negocio

Dados de transparencia publica existem em grande volume, mas nem sempre sao faceis de consumir, cruzar e interpretar. Arquivos de despesas, contratos e documentos legais ficam separados, exigindo conhecimento tecnico para baixar, tratar, consultar e transformar essas informacoes em analises uteis.

O GovInsight AI organiza esse fluxo em uma aplicacao local, permitindo identificar concentracao de gastos, fornecedores relevantes, contratos fora do padrao e fontes documentais relacionadas ao tema.

## Arquitetura do projeto

```mermaid
flowchart LR
    A["Portal da Transparencia API/CSV"] --> B["Coleta automatizada"]
    B --> C["Dados brutos em data/raw"]
    C --> D["ETL Python + pandas"]
    D --> E["SQLite"]
    E --> F["Streamlit"]
    F --> G["Dashboard analitico"]
    E --> H["Agente analista"]
    H --> I["Insights em Markdown"]
    F --> J["Relatorio PDF"]
    K["Documentos locais"] --> L["RAG inicial"]
    L --> F
```

## Stack utilizada

- **Python**: scripts de coleta, ETL, analise e automacao.
- **pandas**: leitura, limpeza, transformacao e agregacao dos dados.
- **SQLite**: persistencia local das tabelas analiticas.
- **Streamlit**: interface web e dashboard.
- **Plotly**: graficos interativos.
- **Requests**: consumo da API do Portal da Transparencia.
- **ReportLab**: geracao de relatorio PDF.
- **pypdf**: extracao simples de texto de PDFs.
- **unittest**: testes automatizados.

## Modelo de dados

O modelo atual trabalha com duas tabelas principais:

- `despesas`: dados de execucao de despesas, com orgao, categoria, unidade gestora, UF, valores pagos e periodo.
- `contratos`: dados de contratos publicos, com orgao, fornecedor, CNPJ, modalidade, objeto, UF, valor contratado e situacao.

Tambem existem arquivos auxiliares para documentos, relatorios e insights:

- `data/documents/`: documentos usados na busca RAG inicial.
- `reports/relatorio_govinsight.pdf`: relatorio executivo gerado.
- `reports/insights_contratos.md`: insights gerados pelo agente analista.

## Estrutura do repositorio

| Caminho | Descricao |
| --- | --- |
| `app.py` | Aplicacao principal em Streamlit. |
| `automation/` | Scripts de coleta automatizada via API. |
| `etl/` | Scripts de tratamento e carga de despesas e contratos. |
| `dashboard/` | Funcoes de leitura, KPIs e fontes do dashboard. |
| `agents/` | Agente analista de contratos. |
| `anomaly_detection/` | Deteccao de anomalias com IQR. |
| `chatbot/` | Perguntas guiadas e chat por regras. |
| `rag/` | Busca simples em documentos locais. |
| `reports/` | Gerador de relatorio PDF. |
| `sql/schema_validacoes.sql` | Consultas SQL de validacao e auditoria. |
| `data/` | Amostras didaticas e estrutura de dados. |
| `docs/` | Documentacao de etapas, fontes, diario e publicacao. |
| `tests/` | Testes automatizados do projeto. |

## Preview

Sugestoes de capturas para adicionar ao repositorio:

- aba **Visao geral**, com KPIs principais;
- aba **Contratos**, com ranking de fornecedores;
- aba **Fontes**, mostrando rastreabilidade dos arquivos;
- arquivo `reports/insights_contratos.md`, gerado pelo agente analista.

## Como executar

1. Clone o repositorio:

```bash
git clone https://github.com/CorreaVictorHugo/Gov_Insiht.git
cd Gov_Insiht
```

2. Crie e ative um ambiente virtual:

```bash
python -m venv venv
venv\Scripts\activate
```

3. Instale as dependencias:

```bash
pip install -r requirements.txt
```

4. Configure a chave da API:

```bash
copy .env.example .env
```

Depois, preencha `PORTAL_TRANSPARENCIA_API_KEY` no arquivo `.env`.

5. Carregue despesas ou contratos:

```bash
python etl/processar_despesas.py
python etl/processar_contratos.py
```

Para atualizar contratos oficiais via API:

```bash
python automation/atualizar_contratos_api.py --data-inicial 01/01/2025 --data-final 31/12/2025 --max-paginas 2
```

6. Execute o agente analista:

```bash
python agents/agente_analista_contratos.py
```

7. Abra o dashboard:

```bash
streamlit run app.py
```

## Consultas de validacao

O projeto inclui consultas SQL para validar tabelas, volumes, totais e rankings:

[sql/schema_validacoes.sql](sql/schema_validacoes.sql)

Exemplos:

```sql
SELECT COUNT(*) AS total_contratos
FROM contratos;

SELECT fornecedor, SUM(valor_contrato) AS valor_total
FROM contratos
GROUP BY fornecedor
ORDER BY valor_total DESC;
```

## Testes automatizados

Execute:

```bash
python -m unittest discover -s tests
```

Os testes cobrem:

- ETL de despesas e contratos;
- conversao de valores;
- KPIs;
- chat por regras;
- RAG inicial;
- automacao de contratos;
- agente analista;
- deteccao de anomalias.

## O que este projeto demonstra

- Capacidade de transformar dados publicos em uma aplicacao analitica.
- Uso de Python para coleta, ETL, automacao e analise.
- Modelagem local em SQLite para consumo no dashboard.
- Criacao de indicadores e visualizacoes.
- Analise pratica de contratos e fornecedores.
- Rastreabilidade de fontes e arquivos.
- Uso inicial de RAG para consulta documental.
- Geração automatizada de relatorio e insights.
- Organizacao incremental de projeto para portfolio.

## Melhorias futuras

- Adicionar screenshots ao README.
- Criar deploy gratuito da aplicacao.
- Evoluir RAG para embeddings com ChromaDB.
- Integrar modelo local com Ollama.
- Adicionar agendamento automatico da coleta.
- Coletar mais orgaos e periodos pela API.
- Criar camada historica para comparar meses/anos.
- Adicionar graficos ao PDF executivo.

## Autor

**Victor Hugo Nunes Correa**  
Projeto desenvolvido para portfolio em Analise de Dados, Engenharia de Dados, Business Intelligence e IA aplicada a dados publicos.
