
import pandas as pd

# ==========================================
# 1. LOAD CLEANED DATA
# ==========================================

df = pd.read_csv("data/patent_data_cleaned.csv")

# Remove records without a company name for this analysis
df = df.dropna(subset=["company_name"])
df = df[df["company_name"].str.strip() != ""]

# ==========================================
# 2. COMPANY PORTFOLIO ANALYSIS
# ==========================================

company_analysis = df.groupby("company_name").agg(
    patent_count=("patent_id", "count"),
    avg_citations=("cite_count", "mean"),
    avg_kogan_value=("kogan_etal_val", "mean"),
    avg_kelly_value=("kelly_etal_val_10", "mean")
).reset_index()

company_analysis = company_analysis.sort_values(
    by="patent_count", ascending=False
)

print("\n--- TOP 15 COMPANIES BY PATENT COUNT ---")
print(company_analysis.head(15).to_string(index=False))

company_analysis.to_csv(
    "data/company_analysis.csv", index=False
)

print("\nCompany portfolio analysis saved!")


# ==========================================
# 3. COMPANY-YEAR FINANCIAL ANALYSIS
# ==========================================

company_year_analysis = df.groupby(
    ["company_name", "app_year"]
).agg(
    patent_count=("patent_id", "count"),
    avg_citations=("cite_count", "mean"),
    avg_kogan_value=("kogan_etal_val", "mean"),
    avg_kelly_value=("kelly_etal_val_10", "mean"),
    revenue=("revenue", "median"),
    ebitda=("ebitda", "median"),
    rd_expense=("rd_expense", "median"),
    market_cap=("market_cap", "median")
).reset_index()

company_year_analysis = company_year_analysis.sort_values(
    ["company_name", "app_year"]
)

print("\n--- COMPANY-YEAR ANALYSIS ---")
print(company_year_analysis.head(15).to_string(index=False))

company_year_analysis.to_csv(
    "data/company_year_analysis.csv", index=False
)

print("\nCompany-year analysis saved!")


# Financial performance indicators

company_year_analysis["ebitda_margin_pct"] = (
    company_year_analysis["ebitda"]
    / company_year_analysis["revenue"]
) * 100

company_year_analysis["rd_intensity_pct"] = (
    company_year_analysis["rd_expense"]
    / company_year_analysis["revenue"]
) * 100

print("\n--- FINANCIAL PERFORMANCE INDICATORS ---")

print(
    company_year_analysis[
        [
            "company_name",
            "app_year",
            "patent_count",
            "ebitda_margin_pct",
            "rd_intensity_pct"
        ]
    ].head(20).round(2).to_string(index=False)
)

# Save updated dataset
company_year_analysis.to_csv(
    "data/company_year_analysis.csv",
    index=False
)



# ==========================================
# 4. FINANCIAL DATA CONSISTENCY CHECK
# ==========================================

financial_columns = [
    "revenue",
    "ebitda",
    "rd_expense",
    "market_cap"
]

print("\n--- FINANCIAL DATA CONSISTENCY ---")

for column in financial_columns:
    unique_counts = df.groupby("company_name")[column].nunique()

    print(f"\n{column}")
    print(
        "Companies with multiple values:",
        (unique_counts > 1).sum()
    )


# ==========================================
# 5. FINANCIAL RECORD VARIATION
# ==========================================

print("\n--- FINANCIAL RECORD VARIATION ---")

companies = [
    "Visa Inc.",
    "International Business Machines Corporation",
    "Bank of America Corporation"
]

for company in companies:

    company_df = df[df["company_name"] == company]

    print(f"\n{company}")

    print(
        company_df[
            [
                "app_year",
                "revenue",
                "ebitda",
                "rd_expense",
                "market_cap"
            ]
        ].describe().round(2)
    )


print("\n--- ANALYSIS COMPLETED SUCCESSFULLY ---")
