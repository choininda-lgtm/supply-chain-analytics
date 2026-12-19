import sqlite3
from pathlib import Path

db = "db/supply_chain.db"
sql = Path("sql/analysis/seller_performance.sql").read_text(encoding="utf-8")

with sqlite3.connect(db) as conn:
    conn.executescript(sql)

    rows = conn.execute("""
        SELECT
            seller_id,
            seller_city,
            seller_state,
            total_orders,
            total_items,
            total_sales_value,
            eligible_orders,
            late_orders,
            avg_delivery_days,
            late_delivery_rate
        FROM vw_seller_performance
        ORDER BY total_orders DESC
        LIMIT 20
    """).fetchall()

    seller_count = conn.execute("""
        SELECT COUNT(*) FROM vw_seller_performance
    """).fetchone()[0]

    print("SELLER PERFORMANCE ANALYSIS")
    print("=" * 130)
    print(f"Total Sellers Analyzed: {seller_count:,}")
    print("\nTOP 20 SELLERS BY ORDER VOLUME")
    print("-" * 130)

    print(
        f"{'Seller ID':<25}"
        f"{'City':<18}"
        f"{'State':<7}"
        f"{'Orders':>9}"
        f"{'Items':>9}"
        f"{'Sales (BRL)':>16}"
        f"{'Eligible':>10}"
        f"{'Late':>7}"
        f"{'Avg Days':>10}"
        f"{'Late %':>9}"
    )

    for r in rows:
        print(
            f"{r[0][:23]:<25}"
            f"{str(r[1])[:16]:<18}"
            f"{str(r[2]):<7}"
            f"{r[3]:>9,}"
            f"{r[4]:>9,}"
            f"{r[5]:>16,.2f}"
            f"{r[6]:>10,}"
            f"{r[7]:>7,}"
            f"{str(r[8]):>10}"
            f"{str(r[9]) + '%' if r[9] is not None else 'N/A':>9}"
        )

