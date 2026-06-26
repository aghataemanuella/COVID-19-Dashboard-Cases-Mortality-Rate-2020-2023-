# COVID-19 Dashboard: Cases & Mortality Rate (2020–2023)

<p align="center">
  <img src="images/sistema1.png" alt="tela principal do dashboard" width="700">
</p>

<p align="center">
  <img src="images/sistema2.png" alt="tela principal do dashboard com KPIS e gráfico" width="700">
</p>

> Dashboard para visualização dos dados de COVID-19 da Johns Hopkins University (JHU). O projeto realiza um pipeline ETL completo sobre os dados brutos, armazenando os resultados em um banco DuckDB, e exibe os dados via Streamlit com filtros por país, KPIs e gráficos de evolução de casos e taxa de mortalidade.

## 💻 Pré-requisitos

Antes de começar, verifique se você atendeu aos seguintes requisitos:

- Você instalou a versão mais recente de `Python 3.10+`
- Você tem uma máquina `Windows`. O projeto foi desenvolvido e testado no Windows 11. Deve funcionar em Linux e macOS com ajustes de caminho.
- Dataset disponível no [Kaggle — COVID-19 Data Repository (JHU)](https://www.kaggle.com/datasets/antgoldbloom/covid19-data-from-john-hopkins-university)

## 🚀 Instalando o projeto

Clone o repositório:

```
git clone https://github.com/seu-usuario/Data_view_covid_project.git
```

Linux e macOS:

```
pip install -r requirements.txt
```

Windows:

```
pip install -r requirements.txt
```

## ☕ Usando o projeto

Baixe o dataset no Kaggle e coloque os arquivos RAW na pasta `data/raw/`.

Execute o pipeline ETL completo:

```
python main.py
```

Suba o dashboard no navegador:

```
python -m streamlit run dashboard/app.py
```

## ⚠️ Observação importante

No arquivo `dashboard/app.py`, substitua o caminho do banco de dados pelo caminho absoluto da sua máquina:

```python
conn = duckdb.connect(r'C:\seu\caminho\ate\o\projeto\database\covid_data.duckdb')
```

Em uma versão futura, esse caminho será configurado via variável de ambiente (`.env`) para maior portabilidade.

## 🗂️ Estrutura do projeto

```
covid-19-etl/
├── data/
│   └── raw/               ← arquivos CSV brutos da JHU
├── etl/
│   ├── extract.py         ← leitura dos CSVs
│   ├── transform.py       ← limpeza, agrupamento e cálculo de métricas
│   └── load.py            ← persistência no banco DuckDB
├── database/
│   └── covid_data.duckdb  ← banco gerado pelo pipeline
├── dashboard/
│   └── app.py             ← dashboard Streamlit
├── main.py                ← orquestra o pipeline ETL
└── requirements.txt
```

## 🛠️ Tecnologias utilizadas

- Python 3.10+
- Pandas
- DuckDB
- Streamlit
- Plotly
- NumPy

## 📊 Dados

Dataset: [COVID-19 Data Repository — Johns Hopkins University](https://github.com/CSSEGISandData/COVID-19)

Os arquivos RAW utilizados cobrem casos confirmados e mortes em nível de país, de janeiro de 2020 a março de 2023.

## 📝 Licença

Esse projeto está sob licença. Veja o arquivo [LICENÇA](LICENSE.md) para mais detalhes.
