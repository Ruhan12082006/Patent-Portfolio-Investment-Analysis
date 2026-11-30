
import pandas as pd

# Load dataset
df = pd.read_stata("data/patent_data.dta")

# Basic inspection
print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- DATA TYPES ---")
print(df.info())

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe(include="all"))

# 1. Missing values in important columns
print("\n--- IMPORTANT COLUMN MISSING VALUES ---")

important_cols = [
    "company_name",
    "cite_count",
    "kogan_etal_val",
    "kelly_etal_val_10",
    "revenue",
    "ebitda",
    "rd_expense",
    "net_income",
    "market_cap"
]

print(df[important_cols].isnull().sum())

# 2. Duplicate patent records
print("\n--- DUPLICATE PATENTS ---")
print(df["patent_id"].duplicated().sum())

# 3. Number of unique companies
print("\n--- UNIQUE COMPANIES ---")
print(df["company_name"].nunique())

# 4. Application year range
print("\n--- APPLICATION YEAR RANGE ---")
print(df["app_year"].min(), df["app_year"].max())

# 5. Top 10 companies by patent count
print("\n--- TOP 10 COMPANIES ---")
print(df["company_name"].value_counts().head(10))

# 6. Financial data coverage
print("\n--- FINANCIAL DATA COVERAGE ---")
print(df[["revenue", "ebitda", "rd_expense",
          "net_income", "market_cap"]].notna().sum())



# Investigate missing company names

print("\n--- EMPTY COMPANY NAMES ---")

empty_names = df[
    df["company_name"].str.strip() == ""
]

print("Empty company records:", len(empty_names))

print("\n--- SAMPLE EMPTY COMPANY RECORDS ---")
print(
    empty_names[
        ["patent_id", "primary_cpc",
         "cite_count", "revenue", "ebitda"]
    ].head(10)
)

print("\n--- TOP TECHNOLOGY AREAS ---")
print(df["primary_cpc"].value_counts().head(10))

print("\n--- FINANCIAL DATA SUMMARY ---")
print(
    df[["revenue", "ebitda", "rd_expense",
        "net_income", "market_cap"]].describe()
)

print("\n--- PATENT VALUATION SUMMARY ---")
print(
    df[["kogan_etal_val",
        "kelly_etal_val_10",
        "kelly_etal_val_5"]].describe()
)
