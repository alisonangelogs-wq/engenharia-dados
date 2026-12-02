-- =====================================================
-- PROJETO 04 - ANALISE DE DADOS
-- Arquivo: 02_indicadores_gerais.sql
-- Objetivo: Calcular indicadores gerais de vendas
-- =====================================================

SELECT

    COUNT(DISTINCT venda_id) AS total_vendas,

    SUM(quantidade) AS unidades_vendidas,

    SUM(valor_total) AS faturamento_total,

    ROUND(
        AVG(valor_total),
        2
    ) AS ticket_medio,

    ROUND(
        SUM(valor_total) / NULLIF(SUM(quantidade), 0),
        2
    ) AS valor_medio_por_unidade

FROM dw_vendas.fato_vendas;
