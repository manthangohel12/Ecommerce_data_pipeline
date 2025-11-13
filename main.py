from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data
import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
from config import DB_CONFIG

# Run ETL
products, sales = extract_data()
df = transform_data(products, sales)
load_data(df)

# Visualization
engine = create_engine(
    f"mysql+pymysql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}/{DB_CONFIG['database']}"
)

query = """
SELECT DATE_FORMAT(sale_date, '%%Y-%%m') as month,
       SUM(total_price) as revenue
FROM sales_transformed
GROUP BY month
ORDER BY month;
"""
revenue_df = pd.read_sql(query, engine)

plt.figure()
plt.plot(revenue_df['month'], revenue_df['revenue'])
plt.title('Monthly Revenue')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.savefig('reports/monthly_revenue.png')
plt.close()

print("✅ ETL pipeline executed successfully and report generated!")
