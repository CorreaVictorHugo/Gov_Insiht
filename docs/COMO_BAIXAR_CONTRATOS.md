# Como Adicionar Base Oficial de Contratos

Esta etapa substitui a amostra didatica de contratos por uma base oficial.

## Caminho Recomendado

1. Acesse o Portal da Transparencia.
2. Procure a area de download de dados.
3. Busque por dados de contratos ou compras publicas.
4. Baixe um arquivo pequeno primeiro, de preferencia por ano ou mes.
5. Salve o CSV em:

```text
data/raw/contratos_oficiais/contratos.csv
```

Se vier compactado em `.zip`, extraia o CSV para essa pasta.

## Rodar o ETL Oficial

Depois de salvar o arquivo:

```bash
python etl/processar_contratos_oficiais.py
```

Tambem e possivel informar o caminho manualmente:

```bash
python etl/processar_contratos_oficiais.py caminho/do/arquivo.csv
```

## Colunas Esperadas

O ETL tenta reconhecer nomes comuns de colunas para:

- orgao contratante;
- fornecedor;
- CNPJ;
- modalidade;
- objeto;
- UF;
- valor do contrato;
- situacao;
- data do contrato.

Se o arquivo oficial vier com nomes diferentes, o script mostra as colunas encontradas para ajustarmos o mapeamento.

## Observacao

Contratos sao mais uteis para analise pratica que despesas agregadas porque permitem investigar:

- fornecedores mais relevantes;
- concentracao de contratos;
- modalidades de contratacao;
- contratos fora do padrao;
- orgaos que mais contrataram.
