import duckdb
from extract import extract_data
from transform import transform_df_cases
from transform import transform_df_deaths
from transform import merge_tables

def connection_data(df):

    conn = duckdb.connect(r'database\\covid_data.duckdb')

    conn.register('covid_summary_temp',df)

    conn.execute("DROP TABLE IF EXISTS covid_summary")

    conn.execute("CREATE TABLE covid_summary AS SELECT * FROM covid_summary_temp")

    print(conn.execute("SELECT * FROM covid_summary LIMIT 5").fetchdf())

    conn.close()



def main():
    df_extract_cases, df_extract_deaths = extract_data()
    df_cases = transform_df_cases(df_extract_cases)
    df_deaths = transform_df_deaths(df_extract_deaths)
    df_merge = merge_tables(df_cases,df_deaths)
    connection_data(df_merge)



if __name__=='__main__':
    main()