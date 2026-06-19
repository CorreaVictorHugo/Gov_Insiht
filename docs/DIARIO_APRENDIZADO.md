# Diario de Aprendizado

Use este arquivo para registrar o processo. A ideia e mostrar nao so o resultado, mas tambem como voce pensou e evoluiu.

## Modelo de Anotacao

Data:

Etapa:

O que fiz:

O que aprendi:

Dificuldades:

Como resolvi:

Proxima acao:

## Registro Inicial

Data: 2026-06-15

Etapa: 00 - Preparacao

O que fiz:

- defini a proposta do GovInsight AI;
- organizei a estrutura inicial do projeto;
- separei o projeto em etapas de aprendizado.

O que aprendi:

- um bom projeto de portfolio precisa ser explicavel, funcional e evolutivo;
- o MVP deve ser simples o suficiente para terminar, mas forte o suficiente para demonstrar habilidade.

Dificuldades:

- o escopo e grande e mistura dados, IA, dashboard e relatorios.

Como resolvi:

- dividi o projeto em etapas pequenas, cada uma com uma entrega clara.

Proxima acao:

- escolher a primeira fonte de dados publica e gratuita.

## Registro 02

Data: 2026-06-15

Etapa: 01 e 02 - Fonte inicial e ETL

O que fiz:

- escolhi despesas publicas como primeira area de analise;
- criei uma amostra didatica em CSV para o projeto rodar sem depender de download imediato;
- implementei um pipeline ETL com Pandas;
- gerei arquivo tratado e carga em SQLite;
- atualizei o Streamlit para mostrar KPIs, filtros e graficos iniciais.

O que aprendi:

- um ETL separa extracao, transformacao e carga;
- comecar por uma amostra pequena ajuda a entender o fluxo antes de lidar com bases grandes;
- SQLite permite transformar arquivos em uma base consultavel por SQL.

Dificuldades:

- a fonte oficial pode ter arquivos grandes e formatos diferentes.

Como resolvi:

- deixei o pipeline com colunas simples e documentadas, preparado para adaptar quando o CSV oficial for escolhido.

Proxima acao:

- rodar o pipeline localmente;
- validar o dashboard;
- substituir a amostra por um arquivo oficial pequeno.

## Registro 03

Data: 2026-06-16

Etapa: 04 e 07 - Dashboard e anomalias

O que fiz:

- adicionei grafico de despesas por categoria;
- criei um modulo separado para deteccao de anomalias;
- usei a regra IQR para identificar valores muito acima ou abaixo do padrao;
- mostrei as anomalias no dashboard.

O que aprendi:

- IQR significa intervalo interquartil;
- o metodo compara os valores com limites calculados a partir dos quartis;
- uma anomalia estatistica nao significa fraude, apenas um ponto que merece investigacao.

Dificuldades:

- com poucos dados, a deteccao de anomalias pode ser instavel.

Como resolvi:

- mantive o metodo simples e expliquei o resultado como indicio analitico, nao como conclusao definitiva.

Proxima acao:

- criar perguntas guiadas para consulta dos dados;
- depois substituir a amostra por dados publicos oficiais.

## Registro 04

Data: 2026-06-16

Etapa: 05 - Perguntas guiadas

O que fiz:

- confirmei que os dados atuais sao ficticios e didaticos;
- deixei esse aviso visivel no app e na documentacao;
- criei uma primeira versao de perguntas guiadas sem IA generativa;
- usei Pandas para responder perguntas fixas sobre total, orgao, categoria, favorecido e mes.

O que aprendi:

- antes de usar IA, e possivel responder muitas perguntas com regras e agregacoes;
- perguntas guiadas ajudam a preparar o futuro chatbot com mais seguranca;
- separar a logica em um modulo proprio facilita manutencao e testes.

Dificuldades:

- evitar vender os dados ficticios como se fossem reais.

Como resolvi:

- adicionei aviso claro no app, README e documentacao de fontes.

Proxima acao:

- buscar uma base oficial pequena para substituir a amostra ficticia.

## Registro 05

Data: 2026-06-16

Etapa: 01, 02 e 03 - Primeira base oficial

O que fiz:

- copiei o arquivo oficial `202601_Despesas.zip` para `data/raw`;
- extraí o CSV oficial de execucao de despesas;
- inspecionei as 47 colunas do arquivo;
- criei um ETL especifico para a base oficial;
- padronizei as colunas reais para o modelo usado pelo dashboard;
- carreguei os dados oficiais no SQLite.

O que aprendi:

- bases oficiais raramente chegam no mesmo formato que o sistema espera;
- uma etapa importante de engenharia de dados e mapear colunas de origem para um modelo padrao;
- nem toda base de despesa possui fornecedor, entao foi necessario usar unidade gestora como entidade executora.

Dificuldades:

- o CSV oficial usa nomes longos, acentos e valores monetarios no formato brasileiro.

Como resolvi:

- li o arquivo com encoding latin1;
- converti valores com virgula decimal para numero;
- criei `processar_despesas_oficiais.py` sem apagar o ETL didatico.

Proxima acao:

- revisar o dashboard com dados oficiais;
- ajustar textos que ainda falam em favorecido para deixar claro que, na base oficial, isso significa unidade gestora.

## Registro 06

Data: 2026-06-16

Etapa: Auditoria do total oficial

O que fiz:

- comparei a soma do CSV bruto com a soma do CSV tratado e do SQLite;
- identifiquei 53 registros negativos em `Valor Pago (R$)`;
- confirmei que esses negativos somam R$ -4.187.219,49;
- ajustei o ETL oficial para manter valores negativos.

O que aprendi:

- em bases oficiais, valores negativos podem representar estornos ou ajustes;
- remover negativos pode distorcer o total liquido;
- validar totais entre origem, tratado e banco e uma etapa essencial de qualidade de dados.

Dificuldades:

- o valor total parecia estranho porque a base inclui despesas muito grandes, como divida publica.

Como resolvi:

- auditei os maiores orgaos, categorias e lancamentos;
- identifiquei que o Ministerio da Fazenda concentra grande parte do total por amortizacao/refinanciamento da divida e juros.

Proxima acao:

- adicionar no dashboard uma explicacao simples sobre valor pago liquido e grandes concentracoes.

## Registro 07

Data: 2026-06-16

Etapa: Documentacao das etapas

O que fiz:

- criei um documento especifico para registrar as etapas do projeto;
- descrevi as etapas 00, 01, 02, 03 e 04;
- adicionei uma regra para atualizar a documentacao sempre que a etapa mudar;
- inclui no app um resumo da etapa atual.

O que aprendi:

- documentar aos poucos evita perder o raciocinio do projeto;
- uma boa documentacao mostra nao so o resultado, mas tambem o processo de construcao;
- em portfolio, explicar as etapas ajuda a demonstrar aprendizado real.

Dificuldades:

- o projeto evolui rapido e pode ficar confuso lembrar o que pertence a cada etapa.

Como resolvi:

- separei um arquivo so para etapas e mantive o diario para registros cronologicos.

Proxima acao:

- sempre que a etapa mudar, atualizar `docs/ETAPAS_PROJETO.md`, `docs/DIARIO_APRENDIZADO.md` e o indicador no app.

## Registro 08

Data: 2026-06-16

Etapa: 05 - Chat com Dados

O que fiz:

- mudei o projeto da etapa 04 para a etapa 05;
- mantive as perguntas guiadas;
- adicionei um campo de texto livre para perguntas sobre os dados;
- implementei interpretacao simples por palavras-chave;
- mantive as respostas baseadas em Pandas, sem IA generativa.

O que aprendi:

- um chat com dados nao precisa comecar usando LLM;
- e mais seguro primeiro responder perguntas com calculos deterministico;
- reconhecer a intencao da pergunta e um passo antes de gerar respostas mais naturais com IA.

Dificuldades:

- texto livre pode ser escrito de muitas formas diferentes.

Como resolvi:

- comecei com poucas intencoes comuns: total, orgao, categoria, unidade gestora e mes.

Proxima acao:

- testar perguntas no app;
- depois decidir se a proxima etapa sera melhorar o chat ou iniciar RAG com documentos.

## Registro 09

Data: 2026-06-16

Etapa: 06 - RAG com Documentos

O que fiz:

- mudei o projeto da etapa 05 para a etapa 06;
- criei um documento local de estudo sobre licitacoes e contratos;
- implementei uma busca textual simples em documentos locais;
- adicionei uma area no app para perguntas sobre documentos;
- mostrei os trechos recuperados e a fonte usada.

O que aprendi:

- RAG significa recuperar contexto antes de responder;
- a resposta fica mais confiavel quando aponta para trechos de origem;
- uma primeira versao pode usar busca textual antes de embeddings.

Dificuldades:

- ainda nao estamos usando embeddings, entao a busca depende muito das palavras usadas na pergunta.

Como resolvi:

- comecei com uma abordagem simples, gratuita e explicavel;
- deixei o codigo separado para facilitar uma evolucao futura com ChromaDB.

Proxima acao:

- testar perguntas sobre licitacao, dispensa, inexigibilidade e transparencia;
- depois evoluir para relatorio PDF ou embeddings locais.

## Registro 10

Data: 2026-06-16

Etapa: 06 - Upload de documentos no RAG

O que fiz:

- mantive o projeto na etapa 06;
- adicionei upload de documentos no Streamlit;
- permiti salvar arquivos `.txt`, `.md` e `.pdf` em `data/documents`;
- adicionei leitura simples de texto em PDFs usando `pypdf`;
- atualizei README e documentacao da etapa.

O que aprendi:

- RAG precisa primeiro transformar arquivos em texto pesquisavel;
- cada formato de arquivo exige um leitor diferente;
- PDF pode ser mais dificil porque nem todo PDF tem texto extraivel.

Dificuldades:

- se o PDF for imagem escaneada, a extracao simples pode retornar texto vazio.

Como resolvi:

- comecei com PDFs que possuem texto selecionavel;
- deixei a estrutura pronta para no futuro adicionar OCR, se necessario.

Proxima acao:

- testar upload com documentos reais;
- avaliar se a proxima melhoria sera embeddings ou relatorio PDF.

## Registro 11

Data: 2026-06-16

Etapa: 07 - Relatorios

O que fiz:

- mudei o projeto da etapa 06 para a etapa 07;
- criei um gerador de relatorio PDF com ReportLab;
- inclui KPIs, ranking de orgaos, categorias e anomalias;
- adicionei um botao no app para gerar e baixar o relatorio.

O que aprendi:

- dashboards ajudam na exploracao, mas relatorios ajudam na comunicacao;
- um relatorio executivo precisa resumir os principais pontos sem depender da pessoa navegar pelo app;
- automatizar relatorios transforma a analise em entrega reutilizavel.

Dificuldades:

- manter o PDF simples e legivel sem transformar isso em uma etapa grande de design.

Como resolvi:

- comecei com tabelas e texto executivo, deixando graficos para uma evolucao futura.

Proxima acao:

- testar a geracao do PDF;
- depois melhorar estetica, adicionar graficos ou evoluir o RAG com embeddings.

## Registro 12

Data: 2026-06-16

Etapa: 08 - Testes e Qualidade

O que fiz:

- mudei o projeto da etapa 07 para a etapa 08;
- criei testes automatizados para anomalias, chatbot, ETL oficial e RAG;
- atualizei o app, README e documentacao de etapas.

O que aprendi:

- testes ajudam a garantir que uma melhoria nao quebre partes anteriores;
- regras de negocio, como conversao de moeda e deteccao de anomalias, devem ser testadas;
- projetos de portfolio ficam mais fortes quando demonstram cuidado com qualidade.

Dificuldades:

- escolher testes pequenos que validem comportamento real sem depender de toda a aplicacao aberta.

Como resolvi:

- testei funcoes isoladas com bases pequenas em memoria.

Proxima acao:

- rodar a suite de testes;
- corrigir qualquer falha encontrada;
- depois decidir entre melhorar visual, embeddings ou deploy.

## Registro 13

Data: 2026-06-16

Etapa: 09 - Preparacao para Portfolio

O que fiz:

- mudei o foco para preparar o projeto para publicacao;
- reescrevi o README com linguagem mais adequada para GitHub;
- destaquei funcionalidades, stack e competencias demonstradas;
- criei um rascunho de post para LinkedIn.

O que aprendi:

- portfolio nao e so codigo, tambem e comunicacao;
- explicar o problema, o processo e as competencias ajuda recrutadores a entenderem o valor do projeto;
- documentar etapas mostra evolucao e aprendizado real.

Dificuldades:

- transformar muitas entregas tecnicas em uma narrativa clara.

Como resolvi:

- organizei o README em secoes objetivas e criei um texto separado para LinkedIn.

Proxima acao:

- melhorar a estetica do app;
- tirar screenshots;
- subir o projeto para o GitHub.

## Registro 14

Data: 2026-06-17

Etapa: 09 - Polimento visual do app

O que fiz:

- reorganizei o app em abas;
- movi os filtros para a barra lateral;
- formatei moeda e numeros no padrao brasileiro;
- deixei as secoes mais separadas para facilitar apresentacao e screenshots;
- rodei testes automatizados depois da mudanca.

O que aprendi:

- a organizacao visual influencia a forma como o projeto e percebido;
- separar funcionalidades por abas deixa uma aplicacao analitica mais facil de navegar;
- melhorias visuais devem preservar a logica de dados ja validada.

Dificuldades:

- equilibrar melhoria visual sem gastar tempo demais com design.

Como resolvi:

- foquei em estrutura, navegacao e legibilidade antes de cores e identidade visual.

Proxima acao:

- revisar o app visualmente no navegador;
- tirar screenshots;
- preparar commit e publicacao no GitHub.

## Registro 15

Data: 2026-06-17

Etapa: 09 - KPI de destaque

O que fiz:

- adicionei KPI para mostrar o orgao que mais gastou;
- adicionei KPI para mostrar a categoria lider;
- os valores respeitam os filtros selecionados no dashboard;
- criei teste para validar o calculo do orgao com maior gasto.

O que aprendi:

- KPIs de destaque ajudam o usuario a entender rapidamente o principal achado;
- metricas devem respeitar o contexto dos filtros para evitar leitura incorreta.

Dificuldades:

- evitar que a tela fique poluida com metricas demais.

Como resolvi:

- coloquei os destaques logo abaixo dos KPIs principais, com apenas dois campos novos.

Proxima acao:

- revisar visualmente a visao geral e tirar screenshot para o README.

## Registro 16

Data: 2026-06-17

Etapa: 10 - Modulo de Contratos Publicos

O que fiz:

- iniciei um modulo de contratos para aumentar a aplicabilidade pratica do projeto;
- criei uma base didatica de contratos;
- implementei ETL para contratos;
- criei leitura e KPIs especificos para contratos;
- adicionei aba de contratos no app.

O que aprendi:

- despesas mostram uma visao macro do gasto publico;
- contratos permitem uma analise mais pratica sobre fornecedores, modalidades e concentracao;
- uma boa aplicacao de transparencia precisa conectar visao orcamentaria e visao contratual.

Dificuldades:

- ainda nao temos a base oficial de contratos no projeto.

Como resolvi:

- comecei com uma amostra didatica para validar a estrutura e deixar a aplicacao pronta para receber a base oficial depois.

Proxima acao:

- baixar uma base oficial de contratos e adaptar o ETL real.

## Registro 17

Data: 2026-06-17

Etapa: 11 - Automacao de Coleta

O que fiz:

- identifiquei que o projeto ainda dependia de downloads manuais;
- criei uma estrutura inicial para automacao;
- adicionei configuracao para chave da API do Portal da Transparencia;
- criei um script base para consultar endpoints e salvar JSON bruto;
- documentei a estrategia de coleta automatizada.

O que aprendi:

- automatizar coleta exige separar busca de dados, armazenamento bruto e ETL;
- APIs oficiais podem exigir chave de acesso;
- variaveis de ambiente evitam colocar chaves diretamente no codigo.

Dificuldades:

- nem todos os dados oficiais possuem link direto simples para download automatizado;
- alguns portais exigem navegador, filtros ou chave de API.

Como resolvi:

- deixei o projeto pronto para usar API oficial quando a chave estiver configurada;
- mantive fallback manual para casos em que o download nao puder ser automatizado imediatamente.

Proxima acao:

- obter chave da API oficial;
- mapear o endpoint correto para despesas e contratos;
- transformar respostas da API em tabelas do SQLite.

## Registro 18

Data: 2026-06-17

Etapa: 11 - Primeira coleta real via API

O que fiz:

- configurei o projeto para carregar a chave do `.env`;
- corrigi o header oficial da API para `chave-api-dados`;
- mapeei o endpoint `/api-de-dados/contratos`;
- coletei contratos reais do orgao 26000 no periodo de 01/01/2025 a 31/12/2025;
- transformei o JSON oficial em tabela `contratos` no SQLite.

O que aprendi:

- a documentacao OpenAPI ajuda a descobrir parametros e schemas oficiais;
- endpoints podem retornar vazio se o filtro for muito restrito;
- automatizar exige testar periodos e orgaos com dados disponiveis.

Dificuldades:

- a primeira consulta para janeiro de 2026 nao retornou registros;
- o header usado inicialmente estava diferente do nome oficial.

Como resolvi:

- consultei o schema OpenAPI e ajustei o header;
- testei um periodo maior em 2025 para validar a coleta real.

Resultado:

- 14 contratos carregados;
- R$ 27.670.029,02 em valor contratado;
- 9 fornecedores identificados.

Proxima acao:

- mapear codigos de orgaos mais relevantes;
- automatizar coleta de multiplos orgaos e periodos.

## Registro 19

Data: 2026-06-17

Etapa: 11 - Coleta de multiplos orgaos

O que fiz:

- criei uma rotina para coletar contratos de varios orgaos;
- consolidei os resultados em um unico JSON bruto;
- criei um script que executa coleta e ETL em sequencia;
- deixei parametros de orgaos, periodo e paginas configuraveis por terminal.

O que aprendi:

- automacao precisa ser parametrizavel para atender diferentes recortes de analise;
- consolidar dados brutos antes do ETL facilita auditoria;
- separar coleta multipla e atualizacao completa deixa o pipeline mais reutilizavel.

Dificuldades:

- a API pode retornar volumes diferentes por orgao e periodo.

Como resolvi:

- adicionei logs simples mostrando quantos contratos cada orgao retornou.

Proxima acao:

- rodar a coleta multipla;
- avaliar se os orgaos padrao sao os mais interessantes para o portfolio.

## Registro 20

Data: 2026-06-17

Etapa: 12 - Agente Analista

O que fiz:

- criei o primeiro agente analitico do projeto;
- o agente le contratos do SQLite;
- calcula valor total, fornecedores, concentracao, rankings e anomalias;
- gera um arquivo Markdown com os principais insights;
- adicionei testes automatizados para validar o agente.

O que aprendi:

- um agente nao precisa comecar usando LLM;
- o primeiro passo e automatizar uma tarefa analitica completa;
- depois a IA generativa pode ser usada para melhorar a explicacao dos achados.

Dificuldades:

- separar bem o que e analise deterministica e o que seria interpretacao por IA.

Como resolvi:

- mantive o agente baseado em regras e calculos, sem gerar conclusoes juridicas ou acusatorias.

Proxima acao:

- executar o agente apos atualizar contratos;
- depois avaliar integracao com LLM local via Ollama.

## Registro 21

Data: 2026-06-17

Etapa: Transparencia das fontes analisadas

O que fiz:

- adicionei uma aba "Fontes" no app;
- listei arquivos brutos, tratados, banco SQLite, documentos e relatorios;
- mostrei tamanho, caminho e data de modificacao de cada arquivo;
- adicionei teste para validar a listagem de fontes.

O que aprendi:

- uma aplicacao de dados precisa deixar claro quais arquivos e fontes estao sendo analisados;
- rastreabilidade aumenta confianca na analise.

Dificuldades:

- o projeto ja possui varias fontes diferentes: CSV, JSON, SQLite, documentos e relatorios.

Como resolvi:

- criei uma tabela unica de fontes e arquivos para consulta dentro do app.

Proxima acao:

- melhorar a descricao das fontes e relacionar cada arquivo a uma etapa do pipeline.

## Registro 22

Data: 2026-06-19

Etapa: Ajuste da aba Fontes

O que fiz:

- removi arquivos tecnicos da listagem visual de fontes;
- escondi `.gitkeep` da aba Fontes;
- mantive apenas arquivos relevantes para analise, auditoria e apresentacao.

O que aprendi:

- nem todo arquivo do repositorio deve aparecer para o usuario final;
- uma tela de fontes deve priorizar rastreabilidade dos dados, nao detalhes internos do Git.

Dificuldades:

- a pasta de documentos precisa manter `.gitkeep`, mas esse arquivo nao tem valor analitico.

Como resolvi:

- filtrei arquivos tecnicos apenas na exibicao, sem apagar nada do projeto.

Proxima acao:

- revisar visualmente a aba Fontes e seguir para a proxima melhoria de portfolio.
