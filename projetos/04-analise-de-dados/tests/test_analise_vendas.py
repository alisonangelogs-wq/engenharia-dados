# =====================================================
# PROJETO 04 - ANALISE DE DADOS
# Arquivo: test_analise_vendas.py
# Objetivo: Validar a extracao e os indicadores
# =====================================================

from src.analise_vendas import extrair_dados


def obter_dados():
    """Carrega os dados reais do Data Warehouse."""
    return extrair_dados()


def test_quantidade_registros():
    dados = obter_dados()

    assert len(dados) == 15


def test_ausencia_de_valores_nulos():
    dados = obter_dados()

    assert dados.isnull().sum().sum() == 0


def test_total_de_vendas():
    dados = obter_dados()

    assert dados["venda_id"].nunique() == 15


def test_total_de_unidades():
    dados = obter_dados()

    assert dados["quantidade"].sum() == 25


def test_faturamento_total():
    dados = obter_dados()

    assert dados["valor_total"].sum() == 16870.00


def test_ticket_medio():
    dados = obter_dados()

    ticket_medio = (
        dados.groupby("venda_id")["valor_total"]
        .sum()
        .mean()
    )

    assert round(ticket_medio, 2) == 1124.67


def test_total_de_categorias():
    dados = obter_dados()

    assert dados["categoria"].nunique() == 6


def test_faturamento_por_categoria():
    dados = obter_dados()

    resumo = dados.groupby("categoria")["valor_total"].sum()

    assert resumo["Computadores"] == 7700.00
    assert resumo["Monitores"] == 3300.00
    assert resumo["Armazenamento"] == 2810.00
    assert resumo["Perifericos"] == 1570.00
    assert resumo["Impressoras"] == 950.00
    assert resumo["Audio"] == 540.00
