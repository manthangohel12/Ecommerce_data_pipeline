import pandas as pd

def transform_data(products, sales):
    # Merge
    df = sales.merge(products, on='product_id', how='left')
    # Add total_price column
    df['total_price'] = df['quantity'] * df['price']
    return df
