# GovInsight AI

Assistente inteligente de transparencia publica com IA.

O GovInsight AI e um projeto de portfolio para transicao para a area de dados. Ele usa dados publicos de execucao de despesas para demonstrar um fluxo completo de dados: ETL, banco SQLite, dashboard, analise exploratoria, deteccao de anomalias, consulta a documentos e geracao de relatorio executivo.

## Objetivo

Construir uma aplicacao gratuita, local e utilizavel para transformar dados publicos em informacoes analiticas acessiveis.

O projeto busca responder perguntas como:

- Qual foi o valor total pago no periodo analisado?
- Quais orgaos concentraram mais despesas?
- Quais categorias economicas tiveram maior volume?
- Existem valores fora do padrao?
- Como consultar conceitos de transparencia, licitacao e contratacao publica?

## Funcionalidades

- carregar dados publicos em um banco SQLite;
- exibir indicadores e graficos em Streamlit;
- responder perguntas simples sobre os dados;
- consultar documentos oficiais com RAG;
- identificar anomalias basicas;
- gerar um relatorio PDF.

## Funcionalidades Implementadas

- ETL com Pandas;
- carga em SQLite;
- dashboard com KPIs, filtros e graficos;
- interface organizada por abas e filtros laterais;
- deteccao inicial de anomalias por IQR;
- perguntas guiadas sobre os dados;
- chat simples com interpretacao por regras;
- RAG inicial com busca em documentos locais;
- upload de documentos `.txt`, `.md` e `.pdf` para consulta;
- geracao de relatorio executivo em PDF;
- testes automatizados com `unittest`;
- modulo inicial de contratos publicos com analise de fornecedores e modalidades.
- estrutura inicial para automacao de coleta via API oficial.
- agente analista deterministico para gerar insights de contratos.

Aviso sobre os dados:

- a base atual em `data/raw/amostra_despesas_publicas.csv` e ficticia e didatica;
- ela existe para validar o pipeline de ponta a ponta;
- a proxima etapa de dados sera substituir essa amostra por um arquivo oficial pequeno.

## Dados Utilizados

O projeto possui dois modos de dados:

- base didatica ficticia, usada no inicio do desenvolvimento;
- base oficial do Portal da Transparencia: execucao de despesas de janeiro de 2026.

Na base oficial, o campo `favorecido` representa a unidade gestora, pois o arquivo de execucao de despesas nao possui fornecedor/favorecido diretamente.

## Stack

- Python
- Pandas
- SQLite
- Streamlit
- Plotly
- ReportLab
- pypdf
- unittest

## Competencias Demonstradas

- Engenharia de dados com Python;
- tratamento de CSV oficial;
- limpeza e padronizacao de dados;
- modelagem simples para dashboard;
- consultas e armazenamento em SQLite;
- criacao de KPIs e visualizacoes;
- analise exploratoria;
- deteccao de anomalias com IQR;
- busca de contexto em documentos;
- geracao automatizada de PDF;
- testes automatizados;
- documentacao incremental de projeto.

## Estrutura

```text
GovInsightAI/
├── app.py
├── requirements.txt
├── data/
│   ├── raw/
│   ├── processed/
│   └── documents/
├── database/
├── etl/
├── dashboard/
├── chatbot/
├── rag/
├── anomaly_detection/
├── reports/
├── docs/
└── tests/
```

## Como Executar

Crie e ative o ambiente virtual:

```bash
python -m venv venv
venv\Scripts\activate
```

Instale as dependencias:

```bash
pip install -r requirements.txt
```

Para rodar com a base didatica:

```bash
python etl/processar_despesas.py
streamlit run app.py
```

Para usar a base oficial de execucao de despesas de janeiro de 2026:

```bash
python etl/processar_despesas_oficiais.py
streamlit run app.py
```

Observacao: na base oficial de execucao de despesas nao ha fornecedor/favorecido. Por isso, o campo `favorecido` do modelo padrao recebe a unidade gestora responsavel pela execucao.

Para carregar a primeira base didatica de contratos:

```bash
python etl/processar_contratos.py
```

Para carregar uma base oficial de contratos:

```bash
python etl/processar_contratos_oficiais.py
```

Veja o passo a passo em [docs/COMO_BAIXAR_CONTRATOS.md](docs/COMO_BAIXAR_CONTRATOS.md).

Para rodar os testes:

```bash
python -m unittest discover -s tests
```

Para preparar automacao com API oficial:

```bash
copy .env.example .env
```

Depois, preencha `PORTAL_TRANSPARENCIA_API_KEY` no arquivo `.env`.

Para coletar contratos pela API:

```bash
python automation/coletar_contratos_api.py
python etl/processar_contratos_api.py
```

Tambem e possivel informar orgao e periodo:

```bash
python automation/coletar_contratos_api.py --codigo-orgao 26000 --data-inicial 01/01/2025 --data-final 31/12/2025 --max-paginas 3
python etl/processar_contratos_api.py
```

Para atualizar contratos de multiplos orgaos em um unico fluxo:

```bash
python automation/atualizar_contratos_api.py --data-inicial 01/01/2025 --data-final 31/12/2025 --max-paginas 2
```

Para gerar insights automaticos de contratos:

```bash
python agents/agente_analista_contratos.py
```

## Etapas do Projeto

O projeto foi construido e documentado por etapas:

- Etapa 00 - Preparacao;
- Etapa 01 - Fonte de dados;
- Etapa 02 - ETL com Pandas;
- Etapa 03 - Banco SQLite;
- Etapa 04 - Dashboard analitico;
- Etapa 05 - Chat com dados;
- Etapa 06 - RAG com documentos;
- Etapa 07 - Relatorios;
- Etapa 08 - Testes e qualidade;
- Etapa 09 - Preparacao para portfolio;
- Etapa 10 - Modulo de contratos publicos;
- Etapa 11 - Automacao de coleta.

Detalhes em [docs/ETAPAS_PROJETO.md](docs/ETAPAS_PROJETO.md).

## Proximas Melhorias

- melhorar a interface visual do dashboard;
- adicionar screenshots ao README;
- evoluir RAG para embeddings com ChromaDB;
- integrar modelo local com Ollama;
- adicionar graficos ao PDF;
- preparar deploy gratuito;
- incluir mais meses de dados oficiais.

## Roadmap

O plano de construcao esta em [docs/PLANO_APRENDIZADO.md](docs/PLANO_APRENDIZADO.md).

As etapas documentadas estao em [docs/ETAPAS_PROJETO.md](docs/ETAPAS_PROJETO.md).

O diario de estudos esta em [docs/DIARIO_APRENDIZADO.md](docs/DIARIO_APRENDIZADO.md).

As fontes de dados estao em [docs/FONTES_DADOS.md](docs/FONTES_DADOS.md).
