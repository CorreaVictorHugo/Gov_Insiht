# Etapas do Projeto

Este documento registra a evolucao do GovInsight AI por etapas. A ideia e facilitar o estudo, a documentacao do portfolio e a explicacao do projeto em entrevistas.

## Etapa 00 - Preparacao

Objetivo:

- organizar a ideia do projeto e transformar o escopo em um plano possivel.

O que foi feito:

- criada a estrutura inicial de pastas;
- criado o README;
- criado o plano de aprendizado;
- criado o diario de aprendizado;
- listadas fontes de dados publicos possiveis.

Entregas:

- `README.md`;
- `docs/PLANO_APRENDIZADO.md`;
- `docs/DIARIO_APRENDIZADO.md`;
- `docs/FONTES_DADOS.md`;
- estrutura base do projeto.

Conceitos aprendidos:

- MVP;
- organizacao de repositorio;
- diferenca entre projeto academico, portfolio e produto utilizavel.

## Etapa 01 - Fonte de Dados

Objetivo:

- escolher uma fonte de dados publica, gratuita e adequada para o primeiro MVP.

O que foi feito:

- escolhida a area de despesas publicas;
- criada uma amostra ficticia para validar o projeto sem depender da base oficial;
- depois adicionada a base oficial `202601_Despesas.csv`, do Portal da Transparencia.

Entregas:

- `data/raw/amostra_despesas_publicas.csv`;
- `data/raw/202601_Despesas.zip`;
- `data/raw/despesas_oficiais/202601_Despesas.csv`;
- documentacao da fonte em `docs/FONTES_DADOS.md`.

Conceitos aprendidos:

- dados abertos;
- diferenca entre dados ficticios e dados oficiais;
- importancia de registrar a origem dos dados;
- cuidado com volume e formato de arquivos publicos.

## Etapa 02 - ETL com Pandas

Objetivo:

- transformar dados brutos em uma base limpa e padronizada.

O que foi feito:

- criado o ETL da base didatica;
- criado o ETL da base oficial;
- padronizadas colunas como `ano`, `mes`, `orgao`, `categoria`, `uf`, `valor`, `periodo` e `trimestre`;
- convertidos valores monetarios brasileiros para numero;
- mantidos valores negativos da base oficial para preservar o total liquido.

Entregas:

- `etl/processar_despesas.py`;
- `etl/processar_despesas_oficiais.py`;
- `data/processed/despesas_tratadas.csv`;
- `data/processed/despesas_oficiais_tratadas.csv`.

Conceitos aprendidos:

- extract, transform, load;
- limpeza de dados;
- conversao de tipos;
- tratamento de valores monetarios;
- validacao de totais;
- importancia de nao remover valores negativos sem entender o contexto.

## Etapa 03 - Banco SQLite

Objetivo:

- carregar os dados tratados em um banco local para consulta pelo dashboard.

O que foi feito:

- criada a base SQLite `database/govinsight.db`;
- criada a tabela `despesas`;
- configurado o dashboard para ler os dados diretamente do banco;
- validado que o banco recebeu a base oficial.

Entregas:

- `database/govinsight.db`;
- `dashboard/dados.py`;
- tabela `despesas`.

Conceitos aprendidos:

- banco local;
- tabela;
- consulta SQL;
- separacao entre processamento de dados e visualizacao.

## Etapa 04 - Dashboard Analitico

Objetivo:

- criar uma interface utilizavel para explorar os dados tratados.

O que foi feito:

- criado dashboard em Streamlit;
- adicionados KPIs principais;
- adicionados filtros por orgao e categoria;
- criados graficos de evolucao mensal, despesas por orgao e despesas por categoria;
- adicionada deteccao inicial de anomalias por IQR;
- adicionadas perguntas guiadas como preparacao para o futuro chatbot.

Entregas:

- `app.py`;
- `anomaly_detection/detectar_anomalias.py`;
- `chatbot/perguntas_guiadas.py`.

Conceitos aprendidos:

- dashboard;
- KPI;
- filtros interativos;
- visualizacao com Plotly;
- anomalias por IQR;
- perguntas analiticas guiadas.

Status:

- concluida como base do dashboard.

## Etapa 05 - Chat com Dados

Objetivo:

- evoluir perguntas guiadas para uma interface de consulta mais parecida com chatbot.

O que foi feito:

- criada uma entrada de texto livre no app;
- adicionada interpretacao simples por palavras-chave;
- reaproveitadas as respostas calculadas com Pandas;
- mantida a decisao de nao usar IA generativa nesta primeira versao do chat.

Entregas:

- atualizacao de `chatbot/perguntas_guiadas.py`;
- nova secao "Chat com Dados" em `app.py`.

Conceitos aprendidos:

- intencao da pergunta;
- regras simples de interpretacao;
- diferenca entre chatbot deterministico e chatbot com LLM;
- importancia de responder com dados calculados, nao com suposicao.

Status:

- concluida como primeira versao do chat.

## Etapa 06 - RAG com Documentos

Objetivo:

- permitir perguntas sobre documentos oficiais usando busca semantica.

O que foi feito:

- criado um documento local de estudo sobre licitacoes e contratos;
- criada uma busca textual simples em documentos `.md` e `.txt`;
- adicionada uma secao de RAG no Streamlit;
- exibidos trechos recuperados e fonte do documento.
- adicionado upload de documentos `.txt`, `.md` e `.pdf`;
- adicionada extracao simples de texto de PDFs.

Entregas:

- `data/documents/lei_licitacoes_resumo_estudo.md`;
- `rag/busca_documentos.py`;
- secao "RAG com Documentos" em `app.py`.
- upload de arquivos no Streamlit.

Conceitos aprendidos:

- recuperacao de contexto;
- trecho relevante;
- fonte documental;
- diferenca entre busca textual simples e RAG com embeddings.
- extracao de texto de arquivos;
- diferenca entre documento salvo e documento indexado.

Status:

- concluida como primeira versao de RAG.

Observacao:

- esta e uma primeira versao leve e gratuita. A evolucao natural e trocar a busca por palavras-chave por embeddings com ChromaDB e modelo local.

## Proximas Etapas

## Etapa 07 - Relatorios

Objetivo:

- gerar relatorios executivos em PDF com indicadores, graficos e insights.

O que foi feito:

- criado gerador de relatorio PDF com ReportLab;
- incluidos KPIs principais;
- incluido ranking de orgaos;
- incluida distribuicao por categoria;
- incluida lista de anomalias pelo metodo IQR;
- adicionado botao no Streamlit para gerar e baixar o PDF.

Entregas:

- `reports/gerar_relatorio.py`;
- botao "Gerar relatorio PDF" em `app.py`;
- arquivo gerado em `reports/relatorio_govinsight.pdf`.

Conceitos aprendidos:

- relatorio executivo;
- comunicacao de resultados;
- geracao automatica de PDF;
- transformacao de analise em artefato compartilhavel.

Status:

- concluida como primeira versao de relatorio.

## Etapa 08 - Testes e Qualidade

Objetivo:

- criar testes automatizados para validar as principais partes do projeto.

O que foi feito:

- adicionados testes para deteccao de anomalias;
- adicionados testes para chat com dados;
- adicionados testes para conversao de valores monetarios no ETL oficial;
- adicionados testes para busca em documentos;
- atualizado o app para indicar a nova etapa.

Entregas:

- `tests/test_anomalias.py`;
- `tests/test_chatbot.py`;
- `tests/test_etl_oficial.py`;
- `tests/test_rag.py`.

Conceitos aprendidos:

- testes automatizados;
- validacao de regra de negocio;
- teste de regressao;
- qualidade de dados e confiabilidade do projeto.

Status:

- concluida como etapa de qualidade.

## Etapa 09 - Preparacao para Portfolio

Objetivo:

- preparar o projeto para publicacao no GitHub e divulgacao no LinkedIn.

O que foi feito:

- reestruturado o README para apresentar melhor o projeto;
- adicionadas secoes de objetivo, funcionalidades, dados utilizados, stack e competencias demonstradas;
- criado modelo de post para LinkedIn.
- reorganizada a interface do Streamlit com filtros laterais e abas;
- adicionada formatacao de moeda e numeros no padrao brasileiro;
- melhorada a estrutura visual para screenshots e demonstracao.

Entregas:

- `README.md` revisado;
- `docs/POST_LINKEDIN.md`.
- `app.py` reorganizado para apresentacao de portfolio.

Conceitos aprendidos:

- comunicacao de projeto;
- narrativa de portfolio;
- traducao de entregas tecnicas em competencias profissionais.

Status:

- concluida como preparacao inicial de portfolio.

## Etapa 10 - Modulo de Contratos Publicos

Objetivo:

- aumentar a aplicabilidade pratica do projeto com analise de contratos, fornecedores, modalidades e concentracao.

O que foi feito:

- criada uma amostra didatica de contratos publicos;
- criado ETL para contratos;
- criada tabela `contratos` no SQLite;
- criada camada de KPIs de contratos;
- adicionada aba "Contratos" no app;
- adicionados rankings de fornecedores e modalidades;
- adicionada deteccao inicial de contratos fora do padrao.

Entregas:

- `data/raw/amostra_contratos_publicos.csv`;
- `etl/processar_contratos.py`;
- `dashboard/contratos.py`;
- aba "Contratos" em `app.py`.

Conceitos aprendidos:

- analise de fornecedores;
- concentracao de contratos;
- modalidades de contratacao;
- diferenca entre visao macro de despesas e visao pratica de contratos.

Status:

- etapa atual do projeto.

Proxima evolucao:

- substituir a amostra didatica por uma base oficial de contratos publicos.

## Etapa 11 - Automacao de Coleta

Objetivo:

- reduzir dependencias de download manual e preparar o projeto para atualizar dados por API ou rotina automatizada.

O que foi feito:

- criada pasta `automation`;
- criada configuracao para chave da API do Portal da Transparencia;
- criado script base para consultar endpoints oficiais e salvar respostas brutas;
- criado `.env.example`;
- documentada a estrategia de automacao.
- implementada coleta real de contratos pela API;
- criado ETL para transformar JSON oficial de contratos em tabela SQLite;
- validada primeira carga oficial de contratos do orgao 26000.
- adicionada coleta de multiplos orgaos;
- criado script de atualizacao completa de contratos via API.

Entregas:

- `automation/README.md`;
- `automation/config.py`;
- `automation/coletar_portal_transparencia.py`;
- `.env.example`.
- `automation/coletar_contratos_api.py`;
- `etl/processar_contratos_api.py`.
- `automation/coletar_contratos_multiplos_orgaos.py`;
- `automation/atualizar_contratos_api.py`.

Conceitos aprendidos:

- coleta automatizada;
- API;
- variavel de ambiente;
- dados brutos;
- separacao entre coleta e ETL.

Status:

- etapa atual do projeto.

Proxima evolucao:

- obter chave da API oficial;
- mapear endpoints reais de despesas e contratos;
- criar rotina mensal de atualizacao.

## Etapa 12 - Agente Analista

Objetivo:

- criar um primeiro agente analitico capaz de executar uma tarefa de ponta a ponta sem interacao manual no dashboard.

O que foi feito:

- criado agente deterministico para contratos;
- o agente le a tabela `contratos`;
- calcula rankings, concentracao e anomalias;
- gera um arquivo Markdown com insights;
- adicionados testes automatizados para o agente.

Entregas:

- `agents/agente_analista_contratos.py`;
- `reports/insights_contratos.md`;
- `tests/test_agente_analista.py`.

Conceitos aprendidos:

- agente analitico;
- execucao autonoma local;
- diferenca entre agente deterministico e agente com LLM;
- geracao automatizada de achados.

Status:

- etapa atual do projeto.

## Regra de Documentacao

Sempre que a etapa mudar:

- atualizar este arquivo;
- atualizar o diario de aprendizado;
- atualizar o indicador de etapa no app;
- registrar objetivo, entregas e conceitos aprendidos.
