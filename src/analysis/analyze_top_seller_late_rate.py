import sqlite3
from pathlib import Path

db = "db/supply_chain.db"
sql = Path("sql/investigation/top_seller_late_rate.sql").read_text(encoding="utf-8")

with sqlite3.connect(db) as conn:
    rows = conn.execute(sql).fetchall()

    print("TOP 20 SELLERS BY LATE DELIVERY RATE")
    print("Minimum 30 eligible orders")
    print("=" * 120)

    for r in rows:
        print(
            f"Seller: {r[0]} | "
            f"Location: {r[1]}, {r[2]} | "
            f"Eligible: {r[6]:,} | "
            f"Late: {r[7]:,} | "
            f"Avg Days: {r[8]} | "
            f"Late Rate: {r[9]}%"
        )

