# Post LinkedIn - Versao Enxuta

Desenvolvi o **GovInsight AI**, um projeto de portfolio focado em Engenharia e Analise de Dados aplicada a transparencia publica.

A ideia foi construir uma aplicacao capaz de coletar, tratar, analisar e apresentar dados publicos de forma mais acessivel.

No projeto trabalhei com:

- coleta automatizada via API do Portal da Transparencia;
- ETL com Python e pandas;
- armazenamento em SQLite;
- dashboard interativo com Streamlit e Plotly;
- analise de despesas publicas;
- modulo de contratos e fornecedores;
- deteccao de anomalias com IQR;
- consulta a documentos com RAG inicial;
- geracao de relatorio PDF;
- agente analista para gerar insights automaticamente;
- testes automatizados.

Um dos pontos mais interessantes foi sair de arquivos brutos e respostas de API ate uma aplicacao funcional, com indicadores, filtros, ranking de fornecedores, rastreabilidade das fontes e insights gerados automaticamente.

Esse projeto me ajudou a praticar um fluxo completo de dados: **coleta -> ETL -> banco -> dashboard -> analise -> relatorio**.

Repositorio:
https://github.com/CorreaVictorHugo/Gov_Insiht

#Dados #Python #Pandas #Streamlit #EngenhariaDeDados #AnaliseDeDados #Portfolio #TransicaoDeCarreira

## Prints recomendados

Use de 3 a 4 imagens no post:

1. **Visao geral**
   - Mostra KPIs principais, valor total, orgao que mais gastou e categoria lider.

2. **Aba Contratos**
   - Mostra valor contratado, fornecedores, concentracao Top 5 e ranking de fornecedores.

3. **Aba Fontes**
   - Mostra rastreabilidade dos arquivos analisados.

4. **Insights do agente**
   - Pode ser print do arquivo `reports/insights_contratos.md` ou da pasta mostrando o arquivo gerado.

## Legenda curta para os prints

Print 1: Dashboard principal com indicadores de despesas publicas.

Print 2: Analise de contratos e fornecedores coletados via API.

Print 3: Rastreabilidade das fontes usadas no projeto.

Print 4: Insights gerados automaticamente pelo agente analista.
