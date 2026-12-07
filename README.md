
# Portfólio de Dados | Análise de Dados, BI e Engenharia de Dados

Projetos práticos desenvolvidos para demonstrar conhecimentos em análise, integração, transformação, armazenamento e visualização de dados.

O portfólio contempla diferentes etapas do ciclo de vida dos dados, desde a extração e validação até a construção de Data Warehouses, análises com Python e SQL, automação de pipelines e desenvolvimento de dashboards interativos.

**Principais tecnologias:** Python, SQL, PostgreSQL, Pandas, Power BI, Docker e Apache Airflow.

---

## Sobre mim

Sou tecnólogo em Análise e Desenvolvimento de Sistemas, formado em 2024, e professor da rede estadual de Pernambuco.

Estou em transição de carreira para a área de Tecnologia e Dados, direcionando meus estudos e projetos para Análise de Dados, Business Intelligence e Engenharia de Dados.

Neste portfólio, apresento aplicações práticas de conhecimentos em programação, bancos de dados, análise, modelagem dimensional, automação e visualização de informações.

Meu objetivo é desenvolver soluções capazes de transformar dados em informações úteis para apoiar processos e decisões de negócio.

---

## Projetos em destaque

### Dashboard de Vendas – Power BI

Desenvolvimento de um dashboard interativo conectado diretamente ao Data Warehouse PostgreSQL, com indicadores comerciais e filtros por categoria e cidade.

**Principais indicadores:**

| Indicador | Resultado |
|---|---:|
| Faturamento total | R$ 16.870,00 |
| Quantidade de vendas | 15 |
| Lucro total | R$ 4.710,00 |
| Ticket médio | R$ 1.124,67 |
| Margem de lucro | 27,92% |
| Unidades comercializadas | 25 |

**Visualização principal do dashboard:**

![Dashboard de Vendas em Power BI](projetos/05-business-intelligence-powerbi/imagens/dashboard_vendas.png)

**Filtros interativos do dashboard:**

![Filtro por categoria](projetos/05-business-intelligence-powerbi/imagens/filtro_categoria.png)

![Filtro por cidade](projetos/05-business-intelligence-powerbi/imagens/filtro_cidade.png)

[Documentação completa do projeto 05](projetos/05-business-intelligence-powerbi/README.md)

---

## Projetos desenvolvidos

| Nº | Projeto | Tecnologias | Status |
|---|---|---|---|
| 01 | [Pipeline ETL – Controle de Jornada](projetos/01-pipeline-controle-jornada/) | Python, Pandas, SQLAlchemy, PostgreSQL, Docker e Pytest | Concluído |
| 02 | [Data Warehouse de Vendas](projetos/02-data-warehouse/) | PostgreSQL, SQL e modelagem dimensional | Concluído |
| 03 | [Orquestração com Apache Airflow](projetos/03-orquestracao-airflow/) | Python, Airflow, Docker e PostgreSQL | Concluído |
| 04 | [Análise de Dados com Python e SQL](projetos/04-analise-de-dados/) | Python, Pandas, Matplotlib e SQL | Concluído |
| 05 | [Dashboard de Vendas com Power BI](projetos/05-business-intelligence-powerbi/) | Power BI e PostgreSQL | Concluído |
| 06 | Dados em Nuvem | A definir | Planejado |

---

## Detalhamento dos projetos

### 01 – Pipeline ETL: Controle de Jornada

**Objetivo:** desenvolver um processo de extração, validação, transformação e carga de registros de jornada de trabalho.

**Implementação:**
- Extração e processamento de dados com Python e Pandas.
- Validação e identificação de registros inconsistentes.
- Separação entre registros válidos e rejeitados.
- Carga no PostgreSQL utilizando SQLAlchemy.
- Testes automatizados com Pytest.
- Ambiente de execução com Docker.

**Resultados:**
- 10 registros processados.
- 10 registros válidos carregados.
- Nenhum registro rejeitado.
- 4 testes automatizados aprovados.

**Tecnologias:** Python, Pandas, SQLAlchemy, PostgreSQL, Psycopg, Docker e Pytest.

[Ver documentação e código do projeto](projetos/01-pipeline-controle-jornada/)

---

### 02 – Data Warehouse de Vendas

**Objetivo:** construir uma estrutura analítica para organizar dados comerciais e facilitar consultas e análises de negócio.

**Implementação:**
- Criação do banco de dados PostgreSQL.
- Desenvolvimento do schema `dw_vendas`.
- Aplicação de modelagem dimensional.
- Construção das dimensões de clientes, produtos e tempo.
- Construção da tabela fato de vendas.
- Desenvolvimento de consultas SQL analíticas.

**Resultados:**

| Estrutura | Registros |
|---|---:|
| Dimensão clientes | 10 |
| Dimensão produtos | 10 |
| Dimensão tempo | 25 |
| Fato vendas | 15 |

**Faturamento total:** R$ 16.870,00.

**Tecnologias:** PostgreSQL e SQL.

[Ver documentação e código do projeto](projetos/02-data-warehouse/)

---

### 03 – Orquestração de Dados com Apache Airflow

**Objetivo:** automatizar e organizar a execução das etapas de um pipeline de dados.

**Implementação:**
- Configuração do Apache Airflow com Docker.
- Utilização do LocalExecutor.
- Desenvolvimento de DAG para o pipeline de vendas.
- Organização das tarefas de extração, transformação e carga.
- Integração com PostgreSQL e Data Warehouse.
- Acompanhamento das execuções pela interface do Airflow.

**Fluxo desenvolvido:**

`Extrair dados → Transformar dados → Carregar dados`

**Tecnologias:** Apache Airflow, Python, Docker e PostgreSQL.

[Ver documentação e código do projeto](projetos/03-orquestracao-airflow/)

---

### 04 – Análise de Dados com Python e SQL

**Objetivo:** explorar os dados do Data Warehouse e gerar indicadores para compreender o desempenho comercial.

**Implementação:**
- Consultas SQL para extração de informações.
- Manipulação e análise de dados com Pandas.
- Análise do faturamento diário.
- Análise do faturamento por categoria.
- Análise do lucro por produto.
- Criação de visualizações com Matplotlib.
- Testes automatizados com Pytest.

**Indicadores analisados:**
- 15 vendas.
- 25 unidades comercializadas.
- R$ 16.870,00 em faturamento.
- R$ 1.124,67 de ticket médio.

**Resultados:** desenvolvimento de análises e visualizações para investigar o comportamento do faturamento, o desempenho das categorias e a lucratividade dos produtos.

**Visualizações desenvolvidas:**

**Faturamento diário:**

![Faturamento diário](projetos/04-analise-de-dados/dashboards/faturamento_diario.png)

**Faturamento por categoria:**

![Faturamento por categoria](projetos/04-analise-de-dados/dashboards/faturamento_por_categoria.png)

**Lucro por produto:**

![Lucro por produto](projetos/04-analise-de-dados/dashboards/lucro_por_produto.png)

**Tecnologias:** Python, Pandas, Matplotlib, SQL, PostgreSQL e Pytest.

[Ver documentação e código do projeto](projetos/04-analise-de-dados/)

---

### 05 – Dashboard de Vendas com Power BI

**Objetivo:** desenvolver um painel interativo para acompanhamento dos indicadores de desempenho comercial.

**Implementação:**
- Conexão do Power BI com PostgreSQL.
- Integração com as tabelas do Data Warehouse.
- Construção de indicadores e visualizações.
- Desenvolvimento de filtros interativos por categoria e cidade.
- Análise de faturamento, vendas, lucro e margem.

**Indicadores do dashboard:**

| Indicador | Resultado |
|---|---:|
| Faturamento total | R$ 16.870,00 |
| Quantidade de vendas | 15 |
| Lucro total | R$ 4.710,00 |
| Ticket médio | R$ 1.124,67 |
| Margem de lucro | 27,92% |
| Unidades comercializadas | 25 |

**Tecnologias:** Power BI e PostgreSQL.

[Ver documentação e arquivos do projeto](projetos/05-business-intelligence-powerbi/)

---

## Arquitetura geral dos projetos

O fluxo abaixo representa as principais tecnologias e etapas trabalhadas no portfólio.

```mermaid
flowchart LR
    A[Fontes de dados] --> B[Python e Pandas]
    B --> C[Validação e transformação]
    C --> D[(PostgreSQL)]
    D --> E[Data Warehouse]
    E --> F[Consultas SQL]
    E --> G[Power BI]
    H[Apache Airflow] -. Orquestração .-> B
    I[Docker] -. Infraestrutura .-> D
    J[Pytest] -. Testes .-> B
```

---

## Tecnologias e ferramentas

| Categoria | Tecnologias |
|---|---|
| Linguagens | Python e SQL |
| Análise de dados | Pandas e Matplotlib |
| Banco de dados | PostgreSQL |
| Integração de dados | ETL e SQLAlchemy |
| Business Intelligence | Power BI |
| Orquestração | Apache Airflow |
| Infraestrutura | Docker e Docker Compose |
| Testes | Pytest |
| Versionamento | Git e GitHub |

---

## Estrutura do repositório

```text
engenharia-dados/
│
├── projetos/
│   ├── 01-pipeline-controle-jornada/
│   ├── 02-data-warehouse/
│   ├── 03-orquestracao-airflow/
│   ├── 04-analise-de-dados/
│   └── 05-business-intelligence-powerbi/
│
├── README.md
└── demais arquivos de configuração
```

Cada projeto possui documentação própria, com informações sobre objetivos, tecnologias, implementação e instruções de execução.

---

## Próximos passos

- Desenvolver o projeto 06 utilizando tecnologias de armazenamento e processamento em nuvem.
- Ampliar as análises com novos indicadores de negócio.
- Desenvolver novos projetos de integração, transformação e visualização de dados.

---

## Contato

**Alison Angelo Gomes da Silva**

Analista de Dados Júnior | Python | SQL | Power BI | ETL

- **LinkedIn:** [linkedin.com/in/alison-angelo-5b51a09b](https://www.linkedin.com/in/alison-angelo-5b51a09b/)
- **GitHub:** [github.com/alisonangelogs-wq](https://github.com/alisonangelogs-wq)
- **E-mail:** alison.angelo.g.s@gmail.com
