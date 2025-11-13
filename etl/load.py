from sqlalchemy import create_engine
from config import DB_CONFIG

def load_data(df):
    engine = create_engine(
        f"mysql+pymysql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}/{DB_CONFIG['database']}"
    )
    df.to_sql('sales_transformed', con=engine, if_exists='replace', index=False)
    print("Data loaded successfully into MySQL!")
