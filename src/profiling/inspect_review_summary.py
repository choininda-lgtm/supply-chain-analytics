import sqlite3

with sqlite3.connect("db/supply_chain.db") as conn:
    print("REVIEW SUMMARY COLUMNS")
    print("=" * 60)

    columns = conn.execute(
        "PRAGMA table_info(vw_review_summary)"
    ).fetchall()

    for column in columns:
        print(column[1])

    print("\nSAMPLE DATA")
    print("=" * 60)

    rows = conn.execute("""
        SELECT *
        FROM vw_review_summary
        LIMIT 5
    """).fetchall()

    for row in rows:
        print(row)
