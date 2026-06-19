# Fontes de Dados

Este arquivo registra fontes publicas gratuitas que podem ser usadas no GovInsight AI.

## Criterios de Escolha

- ser gratuita;
- permitir uso academico e pratico;
- ter dados baixaveis ou API publica;
- ter colunas uteis para analise;
- ser possivel explicar em entrevista.

## Opcoes Iniciais

### Portal da Transparencia

Possiveis dados:

- despesas;
- contratos;
- fornecedores;
- transferencias;
- emendas parlamentares.

Uso no projeto:

- dashboard de gastos;
- ranking de orgaos ou fornecedores;
- evolucao temporal;
- deteccao de anomalias.

Observacao:

- pode exigir cuidado com volume de dados. Para o MVP, usar uma amostra pequena.

### Dados.gov.br

Possiveis dados:

- conjuntos de dados publicados por orgaos federais;
- arquivos CSV;
- APIs documentadas.

Uso no projeto:

- selecionar bases menores e bem documentadas para as primeiras etapas.

### Compras.gov.br

Possiveis dados:

- compras publicas;
- licitacoes;
- contratos;
- fornecedores.

Uso no projeto:

- analise de fornecedores;
- concentracao de contratos;
- comparacao por periodo.

## Fonte Escolhida para o MVP

Fonte recomendada: Portal da Transparencia, com dados de despesas publicas em arquivo baixavel.

Status atual:

- o projeto possui uma amostra ficticia em `data/raw/amostra_despesas_publicas.csv`;
- a amostra foi criada apenas para testar ETL, SQLite, dashboard, anomalias e perguntas guiadas;
- a primeira base oficial adicionada foi `202601_Despesas.csv`, extraida de `202601_Despesas.zip`;
- a base oficial representa execucao de despesas de janeiro de 2026.

Mapeamento da base oficial:

- `Ano e mês do lançamento` -> `ano`, `mes`, `periodo`, `trimestre`;
- `Nome Órgão Superior` -> `orgao`;
- `Nome Categoria Econômica` -> `categoria`;
- `Nome Unidade Gestora` -> `favorecido`;
- `UF` -> `uf`;
- `Valor Pago (R$)` -> `valor`;
- `Valor Empenhado (R$)` -> `valor_empenhado`;
- `Valor Liquidado (R$)` -> `valor_liquidado`;
- `Nome Grupo de Despesa` -> `grupo_despesa`;
- `Nome Elemento de Despesa` -> `elemento_despesa`;
- `Nome Função` -> `funcao`.

Motivo da escolha:

- tem relacao direta com transparencia publica;
- permite criar KPIs, rankings, series temporais e filtros;
- ajuda a demonstrar Pandas, SQL, dashboard e analise exploratoria;
- pode ser usado primeiro com arquivo CSV, sem depender de API;
- depois pode evoluir para API, contratos, fornecedores e documentos.

Escopo inicial sugerido:

- usar uma amostra pequena de despesas;
- analisar ano, mes, orgao, categoria, valor e favorecido, se essas colunas estiverem disponiveis;
- criar perguntas simples para guiar o dashboard.

Perguntas do MVP:

- Qual foi o valor total analisado?
- Quais orgaos tiveram maior volume de despesas?
- Como os gastos evoluiram ao longo dos meses?
- Quais categorias concentraram mais recursos?
- Existem valores muito acima do padrao?

O que fica para depois:

- contratos publicos;
- fornecedores detalhados;
- API automatizada;
- documentos oficiais para RAG;
- modelos locais com Ollama.
