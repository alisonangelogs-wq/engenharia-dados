-- =====================================================
-- PROJETO 04 - ANALISE DE DADOS
-- Arquivo: 05_analise_temporal.sql
-- Objetivo: Analisar o comportamento temporal das vendas
-- =====================================================


-- 1. ANALISE DE VENDAS POR DIA

SELECT

    t.data,

    COUNT(DISTINCT f.venda_id) AS total_vendas,

    SUM(f.quantidade) AS unidades_vendidas,

    SUM(f.valor_total) AS faturamento

FROM dw_vendas.fato_vendas f

INNER JOIN dw_vendas.dim_tempo t
    ON f.sk_tempo = t.sk_tempo

GROUP BY
    t.data

ORDER BY
    t.data;


-- 2. ANALISE DE VENDAS POR MES

SELECT

    t.ano,

    t.mes,

    COUNT(DISTINCT f.venda_id) AS total_vendas,

    SUM(f.quantidade) AS unidades_vendidas,

    SUM(f.valor_total) AS faturamento

FROM dw_vendas.fato_vendas f

INNER JOIN dw_vendas.dim_tempo t
    ON f.sk_tempo = t.sk_tempo

GROUP BY
    t.ano,
    t.mes

ORDER BY
    t.ano,
    t.mes;


-- 3. ANALISE DE VENDAS POR TRIMESTRE

SELECT

    t.ano,

    t.trimestre,

    COUNT(DISTINCT f.venda_id) AS total_vendas,

    SUM(f.quantidade) AS unidades_vendidas,

    SUM(f.valor_total) AS faturamento

FROM dw_vendas.fato_vendas f

INNER JOIN dw_vendas.dim_tempo t
    ON f.sk_tempo = t.sk_tempo

GROUP BY
    t.ano,
    t.trimestre

ORDER BY
    t.ano,
    t.trimestre;
