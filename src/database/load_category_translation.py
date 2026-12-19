from pathlib import Path
import sqlite3
import pandas as pd

db_path = Path("db/supply_chain.db")
source = Path("data/raw/product_category_name_translation.csv")

df = pd.read_csv(source)

with sqlite3.connect(db_path) as conn:
    df.to_sql(
        "stg_category_translation",
        conn,
        if_exists="replace",
        index=False
    )

    count = conn.execute(
        "SELECT COUNT(*) FROM stg_category_translation"
    ).fetchone()[0]

    print("Category translation loaded:", count)
    print("\nSample:")
    print(
        pd.read_sql_query(
            "SELECT * FROM stg_category_translation LIMIT 10",
            conn
        ).to_string(index=False)
    )
