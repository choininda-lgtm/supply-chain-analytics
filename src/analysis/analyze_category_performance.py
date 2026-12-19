import sqlite3
from pathlib import Path

db = "db/supply_chain.db"
sql = Path("sql/analysis/category_performance.sql").read_text(encoding="utf-8")

with sqlite3.connect(db) as conn:
    rows = conn.execute(sql).fetchall()

    print("PRODUCT CATEGORY PERFORMANCE")
    print("=" * 125)

    print(
        f"{'Category':<32}"
        f"{'Items':>10}"
        f"{'Orders':>10}"
        f"{'Sales BRL':>16}"
        f"{'Freight BRL':>16}"
        f"{'Avg Price':>13}"
        f"{'Share':>10}"
    )

    for r in rows:
        print(
            f"{str(r[0])[:30]:<32}"
            f"{r[1]:>10,}"
            f"{r[2]:>10,}"
            f"{r[3]:>16,.2f}"
            f"{r[4]:>16,.2f}"
            f"{r[5]:>13,.2f}"
            f"{r[6]:>9.2f}%"
        )

    print("\nTotal categories:", len(rows))

