# =====================================================
# PROJETO 04 - ANALISE DE DADOS
# Arquivo: visualizacoes.py
# Objetivo: Criar graficos de analise de vendas
# =====================================================

import matplotlib.pyplot as plt
import matplotlib.dates as mdates

from pathlib import Path

from analise_vendas import extrair_dados


# Diretorios do projeto
DIRETORIO_PROJETO = Path(__file__).resolve().parents[1]
DIRETORIO_GRAFICOS = DIRETORIO_PROJETO / "dashboards"

DIRETORIO_GRAFICOS.mkdir(parents=True, exist_ok=True)


def salvar_grafico(figura, nome_arquivo):
    """Salva o grafico no diretorio dashboards."""

    caminho = DIRETORIO_GRAFICOS / nome_arquivo

    figura.savefig(
        caminho,
        dpi=150,
        bbox_inches="tight"
    )

    plt.close(figura)

    print(f"Grafico salvo: {caminho}")


def grafico_faturamento_categoria(dados):
    """Apresenta o faturamento por categoria."""

    resumo = (
        dados.groupby("categoria")["valor_total"]
        .sum()
        .sort_values(ascending=True)
    )

    figura, ax = plt.subplots(figsize=(10, 6))

    resumo.plot(
        kind="barh",
        ax=ax
    )

    ax.set_title("Faturamento por Categoria")
    ax.set_xlabel("Faturamento (R$)")
    ax.set_ylabel("Categoria")
    ax.grid(axis="x", linestyle="--", alpha=0.4)

    for posicao, valor in enumerate(resumo):
        ax.text(
            valor,
            posicao,
            f" R$ {valor:,.2f}",
            va="center"
        )

    figura.tight_layout()

    salvar_grafico(
        figura,
        "faturamento_por_categoria.png"
    )


def grafico_faturamento_diario(dados):
    """Apresenta a evolucao diaria do faturamento."""

    resumo = (
        dados.groupby("data")["valor_total"]
        .sum()
        .sort_index()
    )

    figura, ax = plt.subplots(figsize=(11, 6))

    ax.plot(
        resumo.index,
        resumo.values,
        marker="o",
        linewidth=2
    )

    ax.set_title("Faturamento Diario")
    ax.set_xlabel("Data")
    ax.set_ylabel("Faturamento (R$)")

    ax.xaxis.set_major_formatter(
        mdates.DateFormatter("%d/%m")
    )

    ax.grid(True, linestyle="--", alpha=0.4)

    figura.autofmt_xdate()
    figura.tight_layout()

    salvar_grafico(
        figura,
        "faturamento_diario.png"
    )


def grafico_lucro_por_produto(dados):
    """Apresenta o lucro bruto estimado por produto."""

    dados = dados.copy()

    dados["lucro_bruto_estimado"] = (
        dados["valor_total"]
        - dados["quantidade"] * dados["custo_unitario"]
    )

    resumo = (
        dados.groupby("nome_produto")["lucro_bruto_estimado"]
        .sum()
        .sort_values(ascending=True)
    )

    figura, ax = plt.subplots(figsize=(11, 7))

    resumo.plot(
        kind="barh",
        ax=ax
    )

    ax.set_title("Lucro Bruto Estimado por Produto")
    ax.set_xlabel("Lucro bruto estimado (R$)")
    ax.set_ylabel("Produto")
    ax.grid(axis="x", linestyle="--", alpha=0.4)

    for posicao, valor in enumerate(resumo):
        ax.text(
            valor,
            posicao,
            f" R$ {valor:,.2f}",
            va="center"
        )

    figura.tight_layout()

    salvar_grafico(
        figura,
        "lucro_por_produto.png"
    )


def main():
    print("Extraindo dados para visualizacao...")

    dados = extrair_dados()

    print(f"Registros carregados: {len(dados)}")

    grafico_faturamento_categoria(dados)
    grafico_faturamento_diario(dados)
    grafico_lucro_por_produto(dados)

    print("\nTodos os graficos foram gerados com sucesso!")


if __name__ == "__main__":
    main()
