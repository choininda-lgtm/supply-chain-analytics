from pathlib import Path
import sqlite3

DB_PATH = Path("db/supply_chain.db")

with sqlite3.connect(DB_PATH) as conn:

    print("=" * 70)
    print("ANALYTICAL VIEW RECONCILIATION")
    print("=" * 70)

    checks = [
        (
            "Order count",
            "SELECT COUNT(*) FROM stg_orders",
            "SELECT COUNT(*) FROM vw_order_fulfillment",
        ),
        (
            "Order item count",
            "SELECT COUNT(*) FROM stg_order_items",
            "SELECT COUNT(*) FROM vw_order_item_detail",
        ),
        (
            "Payment record count",
            "SELECT COUNT(*) FROM stg_payments",
            "SELECT SUM(payment_record_count) FROM vw_payment_summary",
        ),
        (
            "Review record count",
            "SELECT COUNT(*) FROM stg_reviews",
            "SELECT SUM(review_record_count) FROM vw_review_summary",
        ),
        (
            "Item price total",
            "SELECT ROUND(SUM(price), 2) FROM stg_order_items",
            "SELECT ROUND(SUM(price), 2) FROM vw_order_item_detail",
        ),
        (
            "Freight total",
            "SELECT ROUND(SUM(freight_value), 2) FROM stg_order_items",
            "SELECT ROUND(SUM(freight_value), 2) FROM vw_order_item_detail",
        ),
        (
            "Payment value total",
            "SELECT ROUND(SUM(payment_value), 2) FROM stg_payments",
            "SELECT ROUND(SUM(total_payment_value), 2) FROM vw_payment_summary",
        ),
    ]

    print("\n[1] SOURCE VS VIEW COMPARISON")

    all_passed = True

    for label, source_sql, view_sql in checks:
        source_value = conn.execute(source_sql).fetchone()[0]
        view_value = conn.execute(view_sql).fetchone()[0]

        passed = source_value == view_value
        all_passed = all_passed and passed

        print(f"\n{label}")
        print("  Source:", source_value)
        print("  View  :", view_value)
        print("  Result:", "PASS" if passed else "FAIL")

    # Category translation join must not multiply item rows.
    print("\n[2] CATEGORY JOIN VALIDATION")

    source_count = conn.execute("""
        SELECT COUNT(*) FROM stg_order_items
    """).fetchone()[0]

    view_count = conn.execute("""
        SELECT COUNT(*) FROM vw_order_item_detail
    """).fetchone()[0]

    print("Order item source rows:", source_count)
    print("Order item view rows  :", view_count)
    print("Result:", "PASS" if source_count == view_count else "FAIL")

    # Orders without payment and review records.
    print("\n[3] ORDERS WITHOUT RELATED RECORDS")

    no_payment = conn.execute("""
        SELECT COUNT(*)
        FROM stg_orders o
        LEFT JOIN stg_payments p ON o.order_id = p.order_id
        WHERE p.order_id IS NULL
    """).fetchone()[0]

    no_review = conn.execute("""
        SELECT COUNT(*)
        FROM stg_orders o
        LEFT JOIN stg_reviews r ON o.order_id = r.order_id
        WHERE r.order_id IS NULL
    """).fetchone()[0]

    print("Orders without payment:", no_payment)
    print("Orders without review :", no_review)

    # Check review average using weighted summary.
    print("\n[4] REVIEW SCORE RECONCILIATION")

    source_avg = conn.execute("""
        SELECT ROUND(AVG(review_score), 4)
        FROM stg_reviews
    """).fetchone()[0]

    summary_avg = conn.execute("""
        SELECT ROUND(
            SUM(average_review_score * review_record_count)
            / SUM(review_record_count), 4
        )
        FROM vw_review_summary
    """).fetchone()[0]

    print("Source average score:", source_avg)
    print("Summary weighted avg:", summary_avg)

    review_pass = abs(source_avg - summary_avg) < 0.0001
    print("Result:", "PASS" if review_pass else "CHECK")

    print("\n" + "=" * 70)
    print("OVERALL:", "PASS" if all_passed and review_pass else "CHECK")
    print("=" * 70)
