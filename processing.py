import pandas as pd


def load_data():
    data = pd.read_csv('machine_data.csv')
    return data


def preprocess_data(data):
    data = data.drop_duplicates()
    data = data.fillna(data.mean())
    return data