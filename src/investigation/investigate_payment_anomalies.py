from pathlib import Path
import pandas as pd

DATA = Path("data/processed")

payments = pd.read_csv(DATA / "payments_clean.csv")
reviews = pd.read_csv(DATA / "reviews_clean.csv")

print("=" * 70)
print("TRANSACTION DATA ANOMALY INVESTIGATION")
print("=" * 70)

# PAYMENT INVESTIGATION
print("\n[1] PAYMENT INSTALLMENT ANOMALIES")

invalid = payments[
    payments["payment_installments"] < 1
]

print("Anomalous records:", len(invalid))

if not invalid.empty:
    print(
        invalid[
            [
                "order_id",
                "payment_sequential",
                "payment_type",
                "payment_installments",
                "payment_value",
            ]
        ].to_string(index=False)
    )

print("\nInstallment distribution:")
print(
    payments["payment_installments"]
    .value_counts(dropna=False)
    .sort_index()
    .to_string()
)

# REVIEW INVESTIGATION
print("\n[2] REVIEW MISSING VALUE BREAKDOWN")

for column in reviews.columns:
    missing = reviews[column].isna().sum()
    percentage = missing / len(reviews) * 100

    print(
        f"{column}: {missing:,} missing "
        f"({percentage:.2f}%)"
    )

print("\n[3] REVIEW SCORE DISTRIBUTION")
print(
    reviews["review_score"]
    .value_counts()
    .sort_index()
    .to_string()
)

print("\n[4] REVIEW COMMENT AVAILABILITY")

print(
    "Rows without comment title:",
    f"{reviews['review_comment_title'].isna().sum():,}"
)

print(
    "Rows without comment message:",
    f"{reviews['review_comment_message'].isna().sum():,}"
)

print(
    "Rows without both comments:",
    f"{reviews[['review_comment_title', 'review_comment_message']].isna().all(axis=1).sum():,}"
)

print("\n[5] INVESTIGATION COMPLETED")
