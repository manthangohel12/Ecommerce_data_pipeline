# E-commerce ETL Pipeline

This project implements a simple end-to-end ETL and reporting workflow for e-commerce data. It:

- Extracts product and sales CSV files from the `data` folder
- Transforms the joined dataset by calculating a `total_price`
- Loads the cleaned data into a MySQL table named `sales_transformed`
- Generates a monthly revenue plot saved to `reports/monthly_revenue.png`

## Project Structure

```
.
├── config.py              # Database connection settings
├── data/                  # Input CSV files (products.csv, sales.csv)
├── etl/
│   ├── extract.py         # Reads CSVs into pandas
│   ├── transform.py       # Joins data and computes total_price
│   └── load.py            # Persists results to MySQL
├── main.py                # Orchestrates the ETL + visualization
├── reports/               # Output artifacts (monthly revenue chart)
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

## Prerequisites

- Python 3.9+
- Local or remote MySQL instance with access credentials in `config.py`
- CSV input files placed in `data/products.csv` and `data/sales.csv`

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Update `config.py` with valid MySQL credentials.

## Running the Pipeline

Execute the ETL and visualization in one step:

```bash
python main.py
```

After successful execution:

- The transformed data is stored in the `sales_transformed` table.
- A revenue trend chart is generated at `reports/monthly_revenue.png`.

## Notes

- Ensure the MySQL user has permissions to create or replace tables.
- If running repeatedly, verify that CSV inputs are refreshed as needed.

