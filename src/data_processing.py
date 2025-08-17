import pandas as pd

def load_and_preprocess_data(filepath):
    diabetes = pd.read_csv(filepath)
    diabetes.fillna(diabetes.mean(), inplace=True)
    return diabetes
