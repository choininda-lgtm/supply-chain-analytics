import sqlite3
from pathlib import Path

db = Path("db/supply_chain.db")
sql = Path("sql/views/payment_coverage.sql").read_text(encoding="utf-8")

with sqlite3.connect(db) as conn:
    conn.executescript(sql)

    print("PAYMENT COVERAGE VALIDATION")
    print("=" * 60)

    print("Total orders:",
          conn.execute(
              "SELECT COUNT(*) FROM vw_order_payment_coverage"
          ).fetchone()[0])

    print("Orders without payment:",
          conn.execute("""
              SELECT COUNT(*)
              FROM vw_order_payment_coverage
              WHERE missing_payment_record = 1
          """).fetchone()[0])

    print("\nAnomalous records:")

    rows = conn.execute("""
        SELECT order_id, order_status, payment_record_count,
               total_payment_value, missing_payment_record
        FROM vw_order_payment_coverage
        WHERE missing_payment_record = 1
    """).fetchall()

    for row in rows:
        print(row)

