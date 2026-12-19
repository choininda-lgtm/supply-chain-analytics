import sqlite3
from pathlib import Path

db = "db/supply_chain.db"
sql = Path("sql/analysis/customer_experience.sql").read_text(encoding="utf-8")

with sqlite3.connect(db) as conn:
    rows = conn.execute(sql).fetchall()

    print("CUSTOMER EXPERIENCE ANALYSIS")
    print("=" * 125)

    headers = [
        "Delivery",
        "Reviewed",
        "Reviews",
        "Avg Score",
        "Rating 1",
        "Rating 2",
        "Rating 3",
        "Rating 4",
        "Rating 5",
        "Low %",
        "High %"
    ]

    print(
        f"{headers[0]:<12}"
        f"{headers[1]:>11}"
        f"{headers[2]:>10}"
        f"{headers[3]:>11}"
        f"{headers[4]:>10}"
        f"{headers[5]:>10}"
        f"{headers[6]:>10}"
        f"{headers[7]:>10}"
        f"{headers[8]:>10}"
        f"{headers[9]:>10}"
        f"{headers[10]:>10}"
    )

    for r in rows:
        print(
            f"{r[0]:<12}"
            f"{r[1]:>11,}"
            f"{r[2]:>10,}"
            f"{r[3]:>11.2f}"
            f"{r[4]:>10,}"
            f"{r[5]:>10,}"
            f"{r[6]:>10,}"
            f"{r[7]:>10,}"
            f"{r[8]:>10,}"
            f"{r[9]:>9.2f}%"
            f"{r[10]:>9.2f}%"
        )

