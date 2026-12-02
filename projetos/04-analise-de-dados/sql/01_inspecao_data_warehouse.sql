-- =====================================================
-- PROJETO 04 - ANALISE DE DADOS E BUSINESS INTELLIGENCE
-- Arquivo: 01_inspecao_data_warehouse.sql
-- Objetivo: Inspecionar a estrutura do Data Warehouse
-- =====================================================

-- 1. Verificar as tabelas disponíveis
SELECT
    table_schema,
    table_name
FROM information_schema.tables
WHERE table_schema = 'dw_vendas'
ORDER BY table_name;


-- 2. Estrutura da dimensão de clientes
SELECT
    column_name,
    data_type
FROM information_schema.columns
WHERE table_schema = 'dw_vendas'
  AND table_name = 'dim_clientes'
ORDER BY ordinal_position;


-- 3. Estrutura da dimensão de produtos
SELECT
    column_name,
    data_type
FROM information_schema.columns
WHERE table_schema = 'dw_vendas'
  AND table_name = 'dim_produtos'
ORDER BY ordinal_position;


-- 4. Estrutura da dimensão de tempo
SELECT
    column_name,
    data_type
FROM information_schema.columns
WHERE table_schema = 'dw_vendas'
  AND table_name = 'dim_tempo'
ORDER BY ordinal_position;


-- 5. Estrutura da tabela fato de vendas
SELECT
    column_name,
    data_type
FROM information_schema.columns
WHERE table_schema = 'dw_vendas'
  AND table_name = 'fato_vendas'
ORDER BY ordinal_position;
