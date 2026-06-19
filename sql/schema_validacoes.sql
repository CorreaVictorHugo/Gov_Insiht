-- Validacoes principais do GovInsight AI
-- Banco esperado: database/govinsight.db

-- 1. Conferir tabelas existentes
SELECT
    name AS tabela
FROM sqlite_master
WHERE type = 'table'
ORDER BY name;

-- 2. Quantidade de registros em despesas
SELECT
    COUNT(*) AS total_despesas,
    SUM(valor) AS valor_total_pago,
    MIN(valor) AS menor_valor,
    MAX(valor) AS maior_valor
FROM despesas;

-- 3. Despesas por orgao
SELECT
    orgao,
    SUM(valor) AS valor_total
FROM despesas
GROUP BY orgao
ORDER BY valor_total DESC;

-- 4. Despesas por categoria economica
SELECT
    categoria,
    SUM(valor) AS valor_total
FROM despesas
GROUP BY categoria
ORDER BY valor_total DESC;

-- 5. Quantidade de contratos e valor total contratado
SELECT
    COUNT(*) AS total_contratos,
    COUNT(DISTINCT fornecedor) AS total_fornecedores,
    SUM(valor_contrato) AS valor_total_contratado
FROM contratos;

-- 6. Ranking de fornecedores por valor contratado
SELECT
    fornecedor,
    COUNT(*) AS quantidade_contratos,
    SUM(valor_contrato) AS valor_total
FROM contratos
GROUP BY fornecedor
ORDER BY valor_total DESC;

-- 7. Ranking de orgaos por valor contratado
SELECT
    orgao,
    COUNT(*) AS quantidade_contratos,
    SUM(valor_contrato) AS valor_total
FROM contratos
GROUP BY orgao
ORDER BY valor_total DESC;

-- 8. Contratos por modalidade
SELECT
    modalidade,
    COUNT(*) AS quantidade_contratos,
    SUM(valor_contrato) AS valor_total
FROM contratos
GROUP BY modalidade
ORDER BY valor_total DESC;

-- 9. Possiveis duplicidades simples em contratos
SELECT
    fornecedor,
    orgao,
    objeto,
    valor_contrato,
    COUNT(*) AS quantidade
FROM contratos
GROUP BY fornecedor, orgao, objeto, valor_contrato
HAVING COUNT(*) > 1;
