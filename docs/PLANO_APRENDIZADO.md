# Plano de Aprendizado e Construcao

Este plano divide o GovInsight AI em etapas pequenas. Cada etapa deve gerar algo executavel, testavel ou explicavel.

## Etapa 00 - Preparacao

Objetivo: organizar o projeto e entender o que sera construido.

Entregas:

- estrutura inicial de pastas;
- README;
- plano de aprendizado;
- diario de anotacoes;
- lista de fontes de dados.

Conceitos:

- o que e um MVP;
- diferenca entre projeto academico, portfolio e produto utilizavel;
- organizacao de repositorio.

## Etapa 01 - Primeira Fonte de Dados

Objetivo: escolher uma fonte publica gratuita e baixar uma amostra pequena.

Entregas:

- arquivo bruto em `data/raw/`;
- anotacao da fonte usada;
- explicacao das colunas principais.

Conceitos:

- dados abertos;
- CSV, JSON e API;
- dicionario de dados;
- qualidade dos dados.

## Etapa 02 - ETL com Pandas

Objetivo: limpar, padronizar e transformar os dados.

Entregas:

- script em `etl/`;
- dados tratados em `data/processed/`;
- verificacoes basicas de qualidade.

Conceitos:

- extract, transform, load;
- tipos de dados;
- valores nulos;
- padronizacao de datas e valores monetarios.

## Etapa 03 - Banco SQLite

Objetivo: carregar os dados tratados em um banco local.

Entregas:

- banco em `database/`;
- script de carga;
- consultas SQL basicas documentadas.

Conceitos:

- tabelas;
- chaves;
- consultas SQL;
- agregacoes.

## Etapa 04 - Dashboard Streamlit

Objetivo: criar uma interface simples e utilizavel.

Entregas:

- KPIs;
- filtros;
- graficos com Plotly;
- ranking de orgaos, fornecedores ou categorias.

Conceitos:

- storytelling com dados;
- metricas;
- filtros;
- layout de dashboard.

## Etapa 05 - Chat com Dados

Objetivo: permitir perguntas simples sobre o banco.

Entregas:

- perguntas predefinidas;
- respostas baseadas em SQL;
- interpretacao em linguagem natural.

Conceitos:

- linguagem natural;
- SQL seguro;
- limitacoes de IA em dados estruturados.

## Etapa 06 - RAG com Documentos

Objetivo: consultar documentos publicos usando busca semantica.

Entregas:

- documentos em `data/documents/`;
- indexacao com embeddings;
- perguntas e respostas com fonte.

Conceitos:

- embeddings;
- chunking;
- banco vetorial;
- retrieval-augmented generation.

## Etapa 07 - Anomalias

Objetivo: identificar pontos fora do padrao.

Entregas:

- modulo em `anomaly_detection/`;
- deteccao por IQR e Z-Score;
- visualizacao das anomalias.

Conceitos:

- media, mediana e desvio padrao;
- outliers;
- falso positivo;
- interpretacao responsavel.

## Etapa 08 - Relatorio PDF

Objetivo: gerar um relatorio executivo.

Entregas:

- PDF com indicadores, graficos e insights;
- resumo executivo;
- lista de anomalias.

Conceitos:

- comunicacao executiva;
- sintese analitica;
- automacao de relatorios.

## Etapa 09 - Portifolio

Objetivo: preparar o projeto para GitHub, LinkedIn e entrevistas.

Entregas:

- README final;
- screenshots;
- video curto ou GIF;
- texto explicando arquitetura, decisoes e aprendizados.

Conceitos:

- documentacao tecnica;
- narrativa de carreira;
- demonstracao de competencias.
