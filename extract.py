import pandas as pd 


def extract_data():

    path_csv_cases = r'data\\raw\\RAW_global_confirmed_cases.csv'
    path_csv_deaths = r'data\\raw\\RAW_global_deaths.csv'

    df_cases = pd.read_csv(path_csv_cases)
    df_deaths = pd.read_csv(path_csv_deaths)

    return df_cases,df_deaths


def main():
    extract_data()
    
if __name__ == "__main__":
    main()