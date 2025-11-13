import pandas as pd

def extract_data():
    products = pd.read_csv('data/products.csv')
    sales = pd.read_csv('data/sales.csv')
    return products, sales
