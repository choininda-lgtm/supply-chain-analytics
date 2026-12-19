import sqlite3
from pathlib import Path

db = "db/supply_chain.db"
sql = Path("sql/views/fulfillment_kpi.sql").read_text(encoding="utf-8")

with sqlite3.connect(db) as conn:
    conn.executescript(sql)

    result = conn.execute(
        "SELECT * FROM vw_fulfillment_kpi"
    ).fetchone()

    print("FINAL FULFILLMENT KPI VIEW")
    print("=" * 60)
    print(result)


