-- =====================================================
-- PROJETO 04 - ANALISE DE DADOS
-- Arquivo: 06_analise_categorias.sql
-- Objetivo: Analisar desempenho por categoria
-- =====================================================

SELECT

    p.categoria,

    COUNT(DISTINCT f.venda_id) AS total_vendas,

    SUM(f.quantidade) AS unidades_vendidas,

    SUM(f.valor_total) AS faturamento,

    SUM(
        f.quantidade * p.custo_unitario
    ) AS custo_total,

    SUM(f.valor_total) -
    SUM(
        f.quantidade * p.custo_unitario
    ) AS lucro_bruto_estimado,

    ROUND(
        (
            (
                SUM(f.valor_total) -
                SUM(f.quantidade * p.custo_unitario)
            ) / NULLIF(SUM(f.valor_total), 0)
        ) * 100,
        2
    ) AS margem_bruta_percentual

FROM dw_vendas.fato_vendas f

INNER JOIN dw_vendas.dim_produtos p
    ON f.sk_produto = p.sk_produto

GROUP BY
    p.categoria

ORDER BY
    faturamento DESC;
