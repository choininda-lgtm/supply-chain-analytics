import sqlite3
from pathlib import Path

db = "db/supply_chain.db"
sql = Path("sql/analysis/geographic_performance.sql").read_text(encoding="utf-8")

with sqlite3.connect(db) as conn:
    rows = conn.execute(sql).fetchall()

    print("STRICT GEOGRAPHIC PERFORMANCE ANALYSIS")
    print("=" * 125)

    print(
        f"{'State':<7}"
        f"{'Orders':>10}"
        f"{'Eligible':>11}"
        f"{'Late':>9}"
        f"{'On Time':>10}"
        f"{'Avg Days':>11}"
        f"{'Late %':>11}"
        f"{'On Time %':>12}"
    )

    for row in rows:
        print(
            f"{row[0]:<7}"
            f"{row[1]:>10,}"
            f"{row[3]:>11,}"
            f"{row[4]:>9,}"
            f"{row[5]:>10,}"
            f"{row[6]:>11}"
            f"{row[7]:>10.2f}%"
            f"{row[8]:>11.2f}%"
        )

