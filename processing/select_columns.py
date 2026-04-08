import pandas as pd

def select_columns(df, selected_columns):
    filtered_df = df[selected_columns].copy()
    return filtered_df