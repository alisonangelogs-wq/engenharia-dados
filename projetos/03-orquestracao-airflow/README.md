
# Projeto 03 — Orquestração de Pipeline ETL com Apache Airflow

## 1. Sobre o projeto

Este projeto implementa a orquestração de um pipeline ETL de vendas utilizando Apache Airflow.

O objetivo é integrar o processo de extração, transformação e carga desenvolvido no Projeto 02 — Data Warehouse, utilizando uma DAG para organizar e executar as etapas de maneira automatizada e sequencial.

A solução utiliza Docker Compose para executar os serviços do Airflow e mantém a comunicação com o PostgreSQL utilizado pelo Data Warehouse.

## 2. Objetivos

- Orquestrar um pipeline ETL com Apache Airflow.
- Organizar as etapas de extração, transformação e carga.
- Integrar módulos Python de um projeto de Engenharia de Dados existente.
- Compartilhar dados intermediários entre tarefas.
- Conectar o Airflow ao PostgreSQL.
- Permitir novas execuções sem duplicar os registros já carregados.
- Acompanhar o estado e os resultados das tarefas.

## 3. Tecnologias utilizadas

- Python 3.13
- Apache Airflow 3.3.2
- PostgreSQL 17
- Pandas
- SQLAlchemy
- Psycopg
- Docker
- Docker Compose

## 4. Arquitetura do pipeline

O fluxo é composto por três tarefas sequenciais:

1. **Extração (`extrair_dados`)**
   - Lê os arquivos CSV de clientes, produtos e vendas por meio dos módulos do Projeto 02.
   - Armazena os arquivos em um diretório exclusivo da execução.

2. **Transformação (`transformar_dados`)**
   - Recupera os arquivos extraídos.
   - Executa as validações de qualidade e as transformações implementadas no Projeto 02.
   - Salva os arquivos tratados para a próxima etapa.

3. **Carga (`carregar_dados`)**
   - Recupera os arquivos tratados.
   - Carrega as dimensões de clientes, produtos e tempo.
   - Carrega os registros na tabela fato de vendas do Data Warehouse.

## 5. Fluxo de execução

```text
        Apache Airflow
              |
              v
       extrair_dados
              |
              v
     transformar_dados
              |
              v
       carregar_dados
              |
              v
       PostgreSQL 17
              |
              v
        Data Warehouse
        ├── dim_clientes
        ├── dim_produtos
        ├── dim_tempo
        └── fato_vendas
```

## 6. Integração com o Projeto 02

O Projeto 03 reutiliza os módulos Python do diretório:

`../02-data-warehouse`

São utilizados os módulos de:

- Extração dos arquivos CSV.
- Transformação e validação dos dados.
- Carga das dimensões.
- Carga da tabela fato.

O diretório do Projeto 02 é disponibilizado aos containers do Airflow por meio de um volume somente para leitura.

Os dados intermediários são armazenados no diretório compartilhado `data/` do Projeto 03.

Cada execução da DAG utiliza um diretório próprio para armazenar os arquivos extraídos e tratados.

## 7. Configuração e execução

### Pré-requisitos

- Docker instalado.
- Docker Compose disponível.
- Projeto 02 configurado.
- PostgreSQL do projeto principal em execução.
- Arquivos de ambiente configurados conforme os exemplos fornecidos.

### Inicialização

Na pasta do Projeto 03, execute:

```bash
docker compose up -d --build
```

### Verificar os serviços

```bash
docker compose ps
```

### Acessar o Airflow

Interface web:

`http://localhost:8081`

### Verificar a DAG

```bash
docker compose exec airflow-api-server airflow dags list
```

### Consultar as tarefas

```bash
docker compose exec airflow-api-server airflow tasks list pipeline_vendas_etl
```

### Executar o pipeline manualmente

```bash
docker compose exec airflow-api-server airflow dags trigger pipeline_vendas_etl
```

Para acompanhar o estado das tarefas de uma execução:

```bash
docker compose exec airflow-api-server airflow tasks states-for-dag-run pipeline_vendas_etl 'RUN_ID'
```

Substitua `RUN_ID` pelo identificador real retornado pelo comando de disparo.

## 8. Configurações da DAG

| Parâmetro | Configuração |
|---|---|
| DAG ID | `pipeline_vendas_etl` |
| Executor | `LocalExecutor` |
| Agendamento | Manual (`schedule=None`) |
| Catchup | `False` |
| Tentativas em caso de falha | 2 |
| Intervalo entre tentativas | 2 minutos |
| Dependência entre tarefas | Sequencial |

A DAG possui três tarefas:

```text
extrair_dados
      |
      v
transformar_dados
      |
      v
carregar_dados
```

## 9. Resultados dos testes

Foram realizadas duas execuções manuais completas da DAG.

Nas duas execuções, as três tarefas terminaram com estado `success`.

### Registros no Data Warehouse

| Tabela | Registros |
|---|---:|
| dim_clientes | 10 |
| dim_produtos | 10 |
| dim_tempo | 25 |
| fato_vendas | 15 |

### Teste de reexecução

Após a segunda execução, as contagens das tabelas permaneceram iguais.

Esse resultado demonstra que, para o conjunto de dados utilizado nos testes, a reexecução do pipeline não provocou duplicação de registros.

A carga utiliza mecanismos de tratamento de conflitos no PostgreSQL, incluindo `ON CONFLICT DO NOTHING`.

## 10. Aprendizados técnicos

- Orquestração de pipelines com Apache Airflow.
- Construção e configuração de DAGs.
- Definição de dependências entre tarefas.
- Execução de funções Python pelo Airflow.
- Compartilhamento de arquivos entre containers.
- Integração entre projetos Python.
- Comunicação entre containers e PostgreSQL.
- Configuração de serviços com Docker Compose.
- Reexecução de pipelines e prevenção de duplicidades.
- Monitoramento e validação de execuções.

## 11. Próximas melhorias

- Implementar testes automatizados específicos para a DAG.
- Criar mecanismos de monitoramento e alertas.
- Melhorar o gerenciamento e a limpeza dos arquivos intermediários.
- Implementar logs estruturados e métricas de execução.
- Avaliar o agendamento automático do pipeline.

## Autor

**Alison Angelo**

GitHub: https://github.com/alisonangelogs-wq
