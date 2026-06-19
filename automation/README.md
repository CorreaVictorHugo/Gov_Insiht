# Automacao de Coleta

Esta pasta concentra scripts para automatizar a obtencao de dados publicos.

## Objetivo

Evitar que o usuario precise baixar arquivos manualmente sempre que quiser atualizar o projeto.

## Estrategia

1. Usar APIs oficiais quando disponiveis.
2. Guardar configuracoes em variaveis de ambiente.
3. Salvar dados brutos em `data/raw/`.
4. Rodar os ETLs para atualizar o SQLite.
5. Manter fallback manual quando o portal exigir download via navegador.

## Portal da Transparencia

A API oficial do Portal da Transparencia pode exigir chave de acesso no header `chave-api-dados`.

Documentacao oficial:

- https://api.portaldatransparencia.gov.br/swagger-ui/index.html
- https://portaldatransparencia.gov.br/api-de-dados

## Fluxo desejado

```text
API ou download oficial
        ↓
data/raw/
        ↓
ETL Python
        ↓
SQLite
        ↓
Streamlit
```

## Proximas tarefas

- criar conta/chave de API quando necessario;
- mapear endpoints oficiais de despesas e contratos;
- automatizar coleta mensal;
- adicionar logs;
- adicionar controle de arquivos ja baixados.
