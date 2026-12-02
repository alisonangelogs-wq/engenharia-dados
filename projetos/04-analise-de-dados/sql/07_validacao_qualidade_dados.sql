-- =====================================================
-- PROJETO 04 - ANALISE DE DADOS
-- Arquivo: 07_validacao_qualidade_dados.sql
-- Objetivo: Validar a qualidade dos dados do DW
-- =====================================================

-- 1. Verificar valores nulos na tabela fato
SELECT
    COUNT(*) AS total_registros,
    COUNT(*) FILTER (WHERE venda_id IS NULL) AS vendas_nulas,
    COUNT(*) FILTER (WHERE sk_cliente IS NULL) AS clientes_nulos,
    COUNT(*) FILTER (WHERE sk_produto IS NULL) AS produtos_nulos,
    COUNT(*) FILTER (WHERE sk_tempo IS NULL) AS datas_nulas,
    COUNT(*) FILTER (WHERE quantidade IS NULL) AS quantidades_nulas,
    COUNT(*) FILTER (WHERE valor_total IS NULL) AS valores_nulos
FROM dw_vendas.fato_vendas;


-- 2. Verificar chaves sem correspondência nas dimensões
SELECT
    COUNT(*) FILTER (WHERE c.sk_cliente IS NULL)
        AS clientes_sem_correspondencia,
    COUNT(*) FILTER (WHERE p.sk_produto IS NULL)
        AS produtos_sem_correspondencia,
    COUNT(*) FILTER (WHERE t.sk_tempo IS NULL)
        AS datas_sem_correspondencia
FROM dw_vendas.fato_vendas f
LEFT JOIN dw_vendas.dim_clientes c
    ON f.sk_cliente = c.sk_cliente
LEFT JOIN dw_vendas.dim_produtos p
    ON f.sk_produto = p.sk_produto
LEFT JOIN dw_vendas.dim_tempo t
    ON f.sk_tempo = t.sk_tempo;


-- 3. Verificar valores inválidos
SELECT
    COUNT(*) FILTER (WHERE quantidade <= 0)
        AS quantidades_invalidas,
    COUNT(*) FILTER (WHERE valor_unitario < 0)
        AS valores_unitarios_invalidos,
    COUNT(*) FILTER (WHERE valor_total < 0)
        AS valores_totais_invalidos
FROM dw_vendas.fato_vendas;


-- 4. Conferir se os totais por categoria
-- correspondem aos totais gerais da tabela fato
WITH totais_gerais AS (
    SELECT
        SUM(valor_total) AS faturamento_geral,
        SUM(quantidade) AS unidades_gerais
    FROM dw_vendas.fato_vendas
),
totais_categorias AS (
    SELECT
        SUM(f.valor_total) AS faturamento_categorias,
        SUM(f.quantidade) AS unidades_categorias
    FROM dw_vendas.fato_vendas f
    INNER JOIN dw_vendas.dim_produtos p
        ON f.sk_produto = p.sk_produto
)
SELECT
    g.faturamento_geral,
    c.faturamento_categorias,
    g.unidades_gerais,
    c.unidades_categorias,
    g.faturamento_geral = c.faturamento_categorias
        AS faturamento_conferido,
    g.unidades_gerais = c.unidades_categorias
        AS unidades_conferidas
FROM totais_gerais g
CROSS JOIN totais_categorias c;
