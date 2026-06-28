import pandas as pd

def transform_data(df):
    df['Age'] = df['Age'] + 1
    return df