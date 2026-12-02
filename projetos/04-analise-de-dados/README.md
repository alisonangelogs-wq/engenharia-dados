
# Projeto 04 — Análise de Dados e Business Intelligence

## 1. Sobre o projeto

Este projeto desenvolve uma solução de análise de dados e Business Intelligence (BI) utilizando SQL, Python e Pandas.

A análise utiliza o Data Warehouse construído no Projeto 02 e integrado ao pipeline de orquestração com Apache Airflow no Projeto 03.

O objetivo é transformar dados comerciais em indicadores que permitam avaliar o desempenho das vendas, dos produtos, dos clientes e das categorias.

O projeto contempla consultas analíticas, processamento de dados, geração de indicadores, visualizações gráficas e testes automatizados.

## 2. Tecnologias utilizadas

- PostgreSQL 17
- SQL
- Python 3.13
- Pandas
- SQLAlchemy
- Psycopg
- Matplotlib
- Pytest
- Docker
- Git e GitHub

## 3. Arquitetura do projeto

O fluxo utiliza o Data Warehouse existente no banco `engenharia_dados`, schema `dw_vendas`.

```text
Data Warehouse PostgreSQL
          |
          v
      Schema dw_vendas
          |
     +----+----+
     |         |
     v         v
  SQL       Python
               |
          SQLAlchemy
               |
            Pandas
     |         |
     +----+----+
          |
          v
    Análises e KPIs
          |
          v
       Matplotlib
          |
          v
    Gráficos em PNG
```

## 4. Estrutura de diretórios

```text
04-analise-de-dados/
│
├── dados/
├── dashboards/
│   ├── faturamento_por_categoria.png
│   ├── faturamento_diario.png
│   └── lucro_por_produto.png
│
├── docs/
│   └── arquitetura.md
│
├── notebooks/
│
├── sql/
│   ├── 01_inspecao_data_warehouse.sql
│   ├── 02_indicadores_gerais.sql
│   ├── 03_analise_produtos.sql
│   ├── 04_analise_clientes.sql
│   ├── 05_analise_temporal.sql
│   ├── 06_analise_categorias.sql
│   └── 07_validacao_qualidade_dados.sql
│
├── src/
│   ├── __init__.py
│   ├── conexao.py
│   ├── analise_vendas.py
│   └── visualizacoes.py
│
├── tests/
│   └── test_analise_vendas.py
│
├── requirements.txt
└── README.md
```

## 5. Análises desenvolvidas

### Análises com SQL

Foram desenvolvidas sete consultas para:

1. Inspecionar a estrutura do Data Warehouse.
2. Calcular os indicadores gerais de vendas.
3. Analisar o desempenho dos produtos.
4. Avaliar o faturamento por cliente.
5. Analisar o comportamento das vendas por período.
6. Comparar o desempenho das categorias.
7. Verificar a qualidade e a consistência dos dados.

### Análises com Python e Pandas

O módulo `src/analise_vendas.py` realiza:

- Extração dos dados do PostgreSQL.
- Integração das tabelas fato e dimensões.
- Cálculo do faturamento total.
- Contagem de vendas e unidades comercializadas.
- Cálculo do ticket médio.
- Agregação de indicadores por categoria.
- Estimativa de custos, lucro bruto e margem bruta.

## 6. Visualizações

O módulo `src/visualizacoes.py` gera três gráficos utilizando Matplotlib.

### Faturamento por categoria

![Faturamento por categoria](dashboards/faturamento_por_categoria.png)

### Evolução diária do faturamento

![Faturamento diário](dashboards/faturamento_diario.png)

### Lucro bruto estimado por produto

![Lucro por produto](dashboards/lucro_por_produto.png)

## 7. Indicadores obtidos

Resultados calculados a partir dos dados disponíveis no Data Warehouse:

| Indicador | Resultado |
|---|---:|
| Total de vendas | 15 |
| Unidades vendidas | 25 |
| Faturamento total | R$ 16.870,00 |
| Ticket médio | R$ 1.124,67 |
| Categorias analisadas | 6 |

### Destaques da análise

- **Computadores:** maior faturamento entre as categorias, com R$ 7.700,00.
- **Periféricos:** maior quantidade de unidades vendidas, com 9 unidades.
- **Áudio:** maior margem bruta estimada, com 47,22%.
- **Notebook Lenovo:** maior faturamento individual entre os produtos, com R$ 4.200,00.

O lucro bruto e as margens apresentados são estimativas baseadas nos custos unitários cadastrados. Não representam lucro líquido.

## 8. Qualidade dos dados

Foi desenvolvido um script SQL específico para verificar:

- Valores nulos nas colunas avaliadas.
- Integridade referencial entre a tabela fato e as dimensões.
- Quantidades e valores inválidos nas regras implementadas.
- Conciliação dos totais de faturamento e unidades.

Nas verificações realizadas, os dados apresentaram consistência.

## 9. Testes automatizados

O projeto utiliza Pytest para verificar os resultados das análises.

Foram implementados oito testes, abrangendo:

- Quantidade de registros.
- Ausência de valores nulos.
- Total de vendas.
- Total de unidades.
- Faturamento total.
- Ticket médio.
- Quantidade de categorias.
- Faturamento por categoria.

**Resultado validado: 8 testes aprovados.**

## 10. Como executar

### Pré-requisitos

- Python 3.13 ou superior.
- Docker.
- PostgreSQL disponível.
- Data Warehouse do Projeto 02 carregado no schema `dw_vendas`.
- Arquivo `.env` configurado na raiz do repositório.

### Criar e ativar o ambiente virtual

Na pasta do projeto:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Instalar as dependências

```bash
pip install -r requirements.txt
```

### Testar a conexão com o PostgreSQL

```bash
python -m src.conexao
```

### Executar a análise de vendas

```bash
python -m src.analise_vendas
```

### Gerar os gráficos

```bash
python -m src.visualizacoes
```

### Executar os testes

```bash
python -m pytest tests/ -v
```

Os scripts SQL podem ser executados no PostgreSQL utilizando o cliente `psql`.

## 11. Considerações sobre os dados

A amostra utilizada contém 15 registros de vendas, referentes ao período de 1º a 15 de junho de 2025.

Os resultados representam exclusivamente os dados disponíveis nessa amostra. Portanto, não permitem afirmar tendências históricas ou padrões sazonais de longo prazo.

## 12. Objetivo de aprendizagem

Este projeto demonstra a aplicação prática de conhecimentos de Engenharia de Dados e Business Intelligence, integrando armazenamento, consultas analíticas, processamento com Python, construção de indicadores, visualização e testes automatizados.

O desenvolvimento também reforça a integração entre SQL e Python na transformação de dados em informações úteis para análise de negócio.

---

**Autor:** Alison Angelo

**Portfólio:** [GitHub — Engenharia de Dados](https://github.com/alisonangelogs-wq/engenharia-dados)
