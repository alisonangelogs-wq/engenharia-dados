# Projeto 05 — Business Intelligence com Power BI

## 1. Objetivo

Desenvolver um dashboard interativo de vendas utilizando Power BI, conectado a um Data Warehouse construído em PostgreSQL.

O objetivo é transformar os dados armazenados no Data Warehouse em indicadores e visualizações que apoiem a análise comercial e a tomada de decisões.

## 2. Tecnologias utilizadas

- Power BI Desktop
- PostgreSQL 17
- Power Query
- Linguagem DAX
- SQL
- Git e GitHub

## 3. Fonte de dados

Os dados foram obtidos do Data Warehouse do Projeto 02, no banco de dados `engenharia_dados`, schema `dw_vendas`.

Tabelas utilizadas:

- `dim_clientes`
- `dim_produtos`
- `dim_tempo`
- `fato_vendas`

## 4. Modelagem de dados

Foi utilizada uma modelagem dimensional em esquema estrela, com a tabela fato de vendas relacionada às dimensões de clientes, produtos e tempo.

## 5. Indicadores desenvolvidos

| Indicador | Resultado |
|---|---:|
| Faturamento Total | R$ 16.870,00 |
| Quantidade de Vendas | 15 |
| Total de Unidades | 25 |
| Ticket Médio | R$ 1.124,67 |
| Custo Total | R$ 12.160,00 |
| Lucro Total | R$ 4.710,00 |
| Margem de Lucro | 27,92% |

## 6. Visualizações

O dashboard apresenta:

- Faturamento por categoria;
- Faturamento por produto;
- Evolução do faturamento por data;
- Faturamento por cidade.

## 7. Filtros interativos

Foram implementados filtros por:

- Categoria;
- Cidade;
- Período.

Os filtros permitem explorar os dados e atualizar os indicadores e gráficos dinamicamente.

## 8. Estrutura do projeto

```text
05-business-intelligence-powerbi/
├── dashboard/
│   └── dashboard_vendas.pbix
├── docs/
│   └── arquitetura.md
└── imagens/
    ├── dashboard_vendas.png
    ├── filtro_categoria.png
    └── filtro_cidade.png
