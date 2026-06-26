import pandas as pd
import duckdb
from extract import extract_data

df_cases, df_deaths = extract_data()

def transform_df_cases(df): #transform cases df
    #print(df.head())
    print(df.shape)




def main():
    transform_df_cases(df_cases)


if __name__ == "__main__":
    main()