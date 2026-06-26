import pandas as pd
import numpy as np
from extract import extract_data


def transform_df_cases(df): 
    
    
    df_covid_cases = df.melt(id_vars = ['Country/Region','Province/State','Lat','Long'],var_name='Date',value_name='Cases')
    df_covid_cases['Date'] = pd.to_datetime(df_covid_cases['Date']).dt.date
   
    print(df_covid_cases['Country/Region'].nunique())
    
    df_covid_cases_by_country = df_covid_cases.groupby(['Country/Region','Date'])['Cases'].sum().reset_index() 

    return df_covid_cases_by_country

def transform_df_deaths(df):
    
    df_covid_deaths = df.melt(id_vars = ['Country/Region','Province/State','Lat','Long'],var_name='Date',value_name='Deaths')
  
    df_covid_deaths['Date'] = pd.to_datetime(df_covid_deaths['Date']).dt.date
    
   
    df_covid_deaths_by_country = df_covid_deaths.groupby(['Country/Region', 'Date'])['Deaths'].sum().reset_index()
    print(df_covid_deaths_by_country.head())


    return df_covid_deaths_by_country

def merge_tables(df1,df2):
    df = pd.merge(df1,df2, on =["Country/Region","Date"])
    df['Mortality_Rate'] = (df['Deaths'] / df['Cases'] * 100).round(2)
    df['Mortality_Rate'] = df['Mortality_Rate'].replace(0, np.nan)
    return df


def main():
    df_cases, df_deaths = extract_data()
    df_covid_cases = transform_df_cases(df_cases)
    df_covid_deaths = transform_df_deaths(df_deaths)

    df_covid_summary = merge_tables(df_covid_cases,df_covid_deaths)
    print(df_covid_summary.head())
    print(df_covid_summary['Mortality_Rate'].isnull().sum())
    print((df_covid_summary['Cases'] == 0).sum())
    

if __name__ == "__main__":
    main()