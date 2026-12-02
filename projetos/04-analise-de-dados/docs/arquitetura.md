
# Projeto 04 — Análise de Dados e Business Intelligence

## 1. Visão geral

Este projeto realiza análises de dados comerciais a partir de um Data Warehouse desenvolvido no Projeto 02 e integrado ao pipeline de orquestração do Projeto 03.

O objetivo é transformar os dados armazenados no PostgreSQL em informações que apoiem a compreensão do desempenho das vendas, dos produtos, dos clientes e das categorias comerciais.

A solução utiliza SQL para consultas analíticas e Python para extração, processamento, validação e visualização dos dados.

## 2. Tecnologias utilizadas

- PostgreSQL 17 — armazenamento dos dados.
- SQL — consultas e indicadores analíticos.
- Python 3.13 — desenvolvimento das análises.
- Pandas — manipulação e agregação dos dados.
- SQLAlchemy — conexão e integração com PostgreSQL.
- Psycopg — driver de conexão PostgreSQL.
- Matplotlib — criação de gráficos.
- Pytest — testes automatizados.
- Docker — execução do ambiente PostgreSQL.

## 3. Arquitetura da solução

O projeto utiliza o Data Warehouse existente no banco `engenharia_dados`, dentro do schema `dw_vendas`.

O fluxo de trabalho é dividido em quatro etapas:

1. Consulta dos dados armazenados no Data Warehouse.
2. Análise dos indicadores por meio de SQL.
3. Extração e processamento dos dados com Python e Pandas.
4. Geração de visualizações e execução de testes automatizados.

### Fluxo simplificado

```text
        DATA WAREHOUSE
          PostgreSQL
              |
              v
       Schema dw_vendas
              |
       +------+------+
       |             |
       v             v
   Consultas SQL   Python
       |          SQLAlchemy
       |             |
       |          Pandas
       |             |
       +------+------+
              |
              v
       Análises e KPIs
              |
              v
       Visualizações
         Matplotlib
              |
              v
       Arquivos PNG
        dashboards/
```

## 4. Modelo de dados utilizado

A análise utiliza as quatro tabelas do Data Warehouse:

| Tabela | Descrição |
|---|---|
| dim_clientes | Informações dos clientes |
| dim_produtos | Informações dos produtos e categorias |
| dim_tempo | Informações de calendário |
| fato_vendas | Registros quantitativos e financeiros das vendas |

A tabela fato_vendas se relaciona com as dimensões por meio das chaves substitutas:

- sk_cliente
- sk_produto
- sk_tempo

## 5. Análises desenvolvidas em SQL

Os scripts SQL foram organizados por finalidade:

| Arquivo | Finalidade |
|---|---|
| 01_inspecao_data_warehouse.sql | Inspeção das tabelas e colunas |
| 02_indicadores_gerais.sql | Indicadores gerais de vendas |
| 03_analise_produtos.sql | Desempenho dos produtos |
| 04_analise_clientes.sql | Desempenho dos clientes |
| 05_analise_temporal.sql | Análise diária, mensal e trimestral |
| 06_analise_categorias.sql | Desempenho por categoria |
| 07_validacao_qualidade_dados.sql | Verificações de qualidade e conciliação |

## 6. Análises desenvolvidas em Python

O módulo `src/analise_vendas.py` realiza:

- Extração dos dados por meio de consultas SQL.
- Integração das tabelas fato e dimensões.
- Cálculo do faturamento total.
- Cálculo da quantidade de unidades vendidas.
- Cálculo do total de vendas.
- Cálculo do ticket médio.
- Agregação de indicadores por categoria.
- Estimativa de custo, lucro bruto e margem bruta.

O processamento utiliza Pandas para manipulação e agregação dos dados.

## 7. Visualizações

O módulo `src/visualizacoes.py` gera três gráficos:

| Arquivo | Conteúdo |
|---|---|
| faturamento_por_categoria.png | Faturamento por categoria |
| faturamento_diario.png | Evolução diária do faturamento |
| lucro_por_produto.png | Lucro bruto estimado por produto |

Os arquivos são armazenados no diretório `dashboards/`.

## 8. Testes automatizados

O arquivo `tests/test_analise_vendas.py` contém oito testes automatizados.

São verificadas as seguintes condições:

- Quantidade de registros extraídos.
- Ausência de valores nulos.
- Quantidade de vendas.
- Total de unidades vendidas.
- Faturamento total.
- Ticket médio.
- Quantidade de categorias.
- Faturamento individual por categoria.

Os testes são executados com:

```bash
python -m pytest tests/ -v
```

Resultado validado durante o desenvolvimento:

**8 testes aprovados.**

Os testes consultam o banco PostgreSQL utilizado pelo projeto. Portanto, o banco precisa estar disponível durante a execução.

## 9. Indicadores obtidos

Com base nos dados disponíveis no Data Warehouse, foram encontrados os seguintes resultados:

| Indicador | Resultado |
|---|---:|
| Total de vendas | 15 |
| Unidades vendidas | 25 |
| Faturamento total | R$ 16.870,00 |
| Ticket médio | R$ 1.124,67 |
| Categorias analisadas | 6 |

## 10. Considerações sobre os resultados

A análise contempla 15 registros de vendas, referentes ao período de 1º a 15 de junho de 2025.

Os indicadores representam a amostra disponível no Data Warehouse e não devem ser interpretados como uma tendência histórica ampla.

O lucro bruto apresentado é uma estimativa calculada com base no custo unitário cadastrado dos produtos. Não representa lucro líquido, pois não considera despesas operacionais, impostos ou outros custos.

## 11. Objetivo de aprendizagem

Este projeto demonstra a aplicação integrada de SQL, Python e ferramentas de análise de dados em um cenário de Business Intelligence.

Também reforça conhecimentos de:

- Consultas analíticas em bancos relacionais.
- Modelagem dimensional.
- Integração entre Python e PostgreSQL.
- Manipulação de dados com Pandas.
- Construção de indicadores de negócio.
- Visualização de dados.
- Testes automatizados e validação de resultados.

## 12. Como executar o projeto

### Pré-requisitos

- Python 3.13 ou superior.
- PostgreSQL 17.
- Data Warehouse do Projeto 02 carregado no schema `dw_vendas`.
- Arquivo `.env` configurado na raiz do repositório.

### Preparação do ambiente

Na pasta do projeto, crie e ative o ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
