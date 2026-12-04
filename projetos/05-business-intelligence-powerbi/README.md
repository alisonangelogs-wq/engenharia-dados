# Projeto 05 — Business Intelligence com Power BI

## Visão geral

Desenvolvimento de um dashboard interativo de vendas utilizando Power BI Desktop, conectado a um Data Warehouse implementado em PostgreSQL.

O projeto transforma dados comerciais em indicadores e visualizações para apoiar a análise de desempenho e a tomada de decisões.

## Dashboard

![Dashboard de Vendas](imagens/dashboard_vendas.png)

## Indicadores de desempenho

| Indicador | Resultado |
|---|---:|
| Faturamento Total | R$ 16.870,00 |
| Quantidade de Vendas | 15 |
| Total de Unidades | 25 |
| Ticket Médio | R$ 1.124,67 |
| Custo Total | R$ 12.160,00 |
| Lucro Total | R$ 4.710,00 |
| Margem de Lucro | 27,92% |

## Análises disponíveis

- Faturamento por categoria;
- Faturamento por produto;
- Evolução do faturamento por data;
- Faturamento por cidade.

## Filtros interativos

O dashboard permite analisar os resultados por categoria, cidade e período.

### Filtro por categoria

![Dashboard filtrado por categoria](imagens/filtro_categoria.png)

### Filtro por cidade

![Dashboard filtrado por cidade](imagens/filtro_cidade.png)

## Tecnologias utilizadas

- Power BI Desktop
- Power Query
- DAX
- PostgreSQL 17
- SQL
- Git e GitHub

## Modelagem de dados

O projeto utiliza um modelo dimensional em esquema estrela, com uma tabela fato de vendas relacionada às dimensões de clientes, produtos e tempo.

Tabelas utilizadas:

- `fato_vendas`
- `dim_clientes`
- `dim_produtos`
- `dim_tempo`

## Arquivo do dashboard

O arquivo desenvolvido no Power BI está disponível em:

`dashboard/dashboard_vendas.pbix`

## Documentação técnica

Consulte [arquitetura.md](docs/arquitetura.md) para conhecer as etapas e a estrutura técnica do projeto.

## Objetivo de aprendizagem

Aplicar conceitos de Business Intelligence, modelagem dimensional, integração com banco de dados, transformação de dados e criação de indicadores utilizando DAX.
