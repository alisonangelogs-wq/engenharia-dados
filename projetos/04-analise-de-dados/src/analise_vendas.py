# =====================================================
# PROJETO 04 - ANALISE DE DADOS
# Arquivo: analise_vendas.py
# Objetivo: Extrair e analisar dados do Data Warehouse
# utilizando Python e Pandas
# =====================================================

import pandas as pd
from sqlalchemy import text

from .conexao import engine


def extrair_dados():
    """Extrai dados de vendas do Data Warehouse."""

    consulta = """
        SELECT
            f.venda_id,
            t.data,
            c.nome AS cliente,
            c.cidade,
            p.nome_produto,
            p.categoria,
            f.quantidade,
            f.valor_unitario,
            f.valor_total,
            p.custo_unitario
        FROM dw_vendas.fato_vendas f

        INNER JOIN dw_vendas.dim_clientes c
            ON f.sk_cliente = c.sk_cliente

        INNER JOIN dw_vendas.dim_produtos p
            ON f.sk_produto = p.sk_produto

        INNER JOIN dw_vendas.dim_tempo t
            ON f.sk_tempo = t.sk_tempo

        ORDER BY t.data, f.venda_id;
    """

    with engine.connect() as conexao:
        dados = pd.read_sql_query(
            text(consulta),
            conexao
        )

    return dados


def analisar_vendas(dados):
    """Apresenta indicadores gerais das vendas."""

    faturamento = dados["valor_total"].sum()
    unidades = dados["quantidade"].sum()
    total_vendas = dados["venda_id"].nunique()
    ticket_medio = dados.groupby("venda_id")["valor_total"].sum().mean()

    print("\n========== INDICADORES GERAIS ==========")
    print(f"Total de vendas: {total_vendas}")
    print(f"Unidades vendidas: {unidades}")
    print(f"Faturamento total: R$ {faturamento:,.2f}")
    print(f"Ticket medio: R$ {ticket_medio:,.2f}")


def analisar_categorias(dados):
    """Agrupa os resultados por categoria."""

    resumo = (
        dados.groupby("categoria")
        .agg(
            unidades=("quantidade", "sum"),
            faturamento=("valor_total", "sum"),
            custo=(
                "custo_unitario",
                lambda custos: (
                    custos * dados.loc[custos.index, "quantidade"]
                ).sum()
            )
        )
        .reset_index()
    )

    resumo["lucro_bruto_estimado"] = (
        resumo["faturamento"] - resumo["custo"]
    )

    resumo["margem_percentual"] = (
        resumo["lucro_bruto_estimado"]
        / resumo["faturamento"]
        * 100
    )

    resumo = resumo.sort_values(
        by="faturamento",
        ascending=False
    )

    print("\n========== RESULTADO POR CATEGORIA ==========")

    print(
        resumo.round(2).to_string(index=False)
    )


def main():
    print("Iniciando analise de vendas...")

    dados = extrair_dados()

    print(f"\nRegistros extraidos: {len(dados)}")

    analisar_vendas(dados)
    analisar_categorias(dados)

    print("\nAnalise concluida com sucesso!")


if __name__ == "__main__":
    main()
