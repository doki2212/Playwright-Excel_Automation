import pandas as pd

def open_report(file_path):
    df = pd.read_csv(file_path)
    return df