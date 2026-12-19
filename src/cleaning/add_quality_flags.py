from pathlib import Path
import pandas as pd

DATA = Path("data/processed")

payments = pd.read_csv(DATA / "payments_clean.csv")
reviews = pd.read_csv(DATA / "reviews_clean.csv")

# Payment quality flags
payments["invalid_installment_count"] = (
    payments["payment_installments"] < 1
)

payments.to_csv(DATA / "payments_qa.csv", index=False)

# Review quality flags
reviews["has_review_title"] = (
    reviews["review_comment_title"].notna()
)

reviews["has_review_message"] = (
    reviews["review_comment_message"].notna()
)

reviews["has_review_comment"] = (
    reviews["has_review_title"] |
    reviews["has_review_message"]
)

reviews.to_csv(DATA / "reviews_qa.csv", index=False)

print("=" * 65)
print("QUALITY FLAGS CREATED")
print("=" * 65)

print("\nPAYMENTS")
print("Total rows:", len(payments))
print(
    "Invalid installment records:",
    payments["invalid_installment_count"].sum()
)

print("\nREVIEWS")
print("Total rows:", len(reviews))
print("Has title:", reviews["has_review_title"].sum())
print("Has message:", reviews["has_review_message"].sum())
print("Has any comment:", reviews["has_review_comment"].sum())
print(
    "No comment:",
    (~reviews["has_review_comment"]).sum()
)

print("\nOutput:")
print(DATA / "payments_qa.csv")
print(DATA / "reviews_qa.csv")
