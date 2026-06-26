import duckdb
import pandas as pd
import streamlit as st
import pyarrow as pa
import plotly.express as px
import os

st.title("🌐COVID-19 Dashboard")
st.subheader("Cases & Mortality Rate (2020–2023)")
st.markdown("---")

st.set_page_config(layout="wide")
conn = duckdb.connect(r"C:\seu\caminho\ate\o\projeto\database\covid_data.duckdb") #substitua com o seu caminho
df_covid = conn.execute("SELECT * FROM covid_summary").fetch_df()

col1, col2 = st.columns([3,3])


with col1:
   
    country_column = conn.execute('SELECT DISTINCT "Country/Region" FROM covid_summary').fetch_df()
    all_country = sorted(country_column['Country/Region'].tolist())
    country_dropdown = st.selectbox("Select country",all_country)
    country_select = df_covid[df_covid['Country/Region'] == country_dropdown]
    st.dataframe(country_select)

    #KPIs
    total_cases = country_select['Cases'].sum()
    total_deaths = country_select['Deaths'].sum()
    mortality_rate = round((total_deaths/total_cases)* 100, 2)

    st.metric("Total Cases",total_cases)
    st.metric("Total Deaths",total_deaths)
    st.metric("Mortality Rate",mortality_rate)

with col2:

   #gráfico
   fig = px.line(country_select, x = "Date", y = "Cases")
   fig2 = px.line(country_select, x = "Date", y = "Deaths")
   st.subheader("📈Covid-19 Cases",divider="blue")
   st.plotly_chart(fig)
   st.subheader("📈Covid-19 Deaths",divider="blue")
   st.plotly_chart(fig2)
