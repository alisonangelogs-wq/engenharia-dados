-- =====================================================
-- PROJETO 04 - ANALISE DE DADOS
-- Arquivo: 04_analise_clientes.sql
-- Objetivo: Analisar o desempenho de vendas por cliente
-- =====================================================

SELECT

    c.cliente_id,

    c.nome,

    c.cidade,

    c.estado,

    COUNT(DISTINCT f.venda_id) AS total_compras,

    SUM(f.quantidade) AS unidades_compradas,

    SUM(f.valor_total) AS faturamento_total,

    ROUND(
        AVG(f.valor_total),
        2
    ) AS ticket_medio

FROM dw_vendas.fato_vendas f

INNER JOIN dw_vendas.dim_clientes c
    ON f.sk_cliente = c.sk_cliente

GROUP BY
    c.cliente_id,
    c.nome,
    c.cidade,
    c.estado

ORDER BY
    faturamento_total DESC;
