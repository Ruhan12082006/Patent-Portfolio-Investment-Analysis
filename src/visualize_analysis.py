import pandas as pd
import matplotlib.pyplot as plt

# Load company analysis
df = pd.read_csv("data/company_analysis.csv")

# Select top 10 companies
top_10 = df.nlargest(10, "patent_count")

# Create bar chart
plt.figure(figsize=(12, 6))
plt.barh(top_10["company_name"], top_10["patent_count"])

plt.xlabel("Number of Patents")
plt.ylabel("Company")
plt.title("Top 10 Companies by Patent Portfolio Size")
plt.gca().invert_yaxis()

plt.tight_layout()
plt.savefig("data/top_10_companies.png", dpi=300)
plt.show()

# Load cleaned patent data
patents = pd.read_csv("data/patent_data_cleaned.csv")

# Count patents per application year
yearly_patents = patents.groupby("app_year")["patent_id"].count()

# Create line chart
plt.figure(figsize=(12, 6))
plt.plot(yearly_patents.index, yearly_patents.values, marker="o")

plt.xlabel("Application Year")
plt.ylabel("Number of Patents")
plt.title("Patent Applications Over Time")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("data/patents_over_time.png", dpi=300)
plt.show()

# Load company-year analysis
company_year = pd.read_csv("data/company_year_analysis.csv")

# Filter IBM
ibm = company_year[
    company_year["company_name"] ==
    "International Business Machines Corporation"
].dropna(subset=["revenue", "ebitda"])

# Sort by year
ibm = ibm.sort_values("app_year")

# Plot revenue and EBITDA
plt.figure(figsize=(12, 6))

plt.plot(ibm["app_year"], ibm["revenue"],
         marker="o", label="Revenue")

plt.plot(ibm["app_year"], ibm["ebitda"],
         marker="o", label="EBITDA")

plt.xlabel("Application Year")
plt.ylabel("Financial Value (Dataset Units)")
plt.title("IBM Revenue vs EBITDA Over Time")
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("data/ibm_financial_trend.png", dpi=300)
plt.show()

# Nokia vs competitors comparison

import pandas as pd
import matplotlib.pyplot as plt

# Load company investment data
df = pd.read_csv("data/company_analysis.csv")

competitors = [
    "Nokia Corporation",
    "International Business Machines Corporation",
    "Fujitsu Limited",
    "Microsoft Corporation",
    "Oracle Corporation",
    "Canon Inc.",
    "NEC Corporation"
]

comparison = df[df["company_name"].isin(competitors)].copy()

# Sort by patent count
comparison = comparison.sort_values(
    "patent_count", ascending=True
)

# Create chart
plt.figure(figsize=(12, 7))

plt.barh(
    comparison["company_name"],
    comparison["patent_count"]
)

plt.xlabel("Number of Patents")
plt.title("Nokia vs Technology Competitors — Patent Portfolio")
plt.tight_layout()

plt.savefig(
    "data/nokia_competitor_comparison.png",
    dpi=300
)

plt.show()

print("\n--- NOKIA VS COMPETITORS ---")
print(
    comparison[
        ["company_name", "patent_count",
         "avg_citations", "avg_kelly_value"]
    ].round(2).to_string(index=False)
)

# Nokia vs competitors — patent quality

# Separate Nokia from competitors
nokia = comparison[
    comparison["company_name"] == "Nokia Corporation"
]

others = comparison[
    comparison["company_name"] != "Nokia Corporation"
]

plt.figure(figsize=(12, 8))

plt.scatter(
    others["avg_citations"],
    others["avg_kelly_value"],
    s=others["patent_count"] * 3,
    alpha=0.6,
    label="Competitors"
)

plt.scatter(
    nokia["avg_citations"],
    nokia["avg_kelly_value"],
    s=nokia["patent_count"] * 3,
    color="red",
    edgecolors="black",
    label="Nokia",
    zorder=5
)

for _, row in comparison.iterrows():
    plt.annotate(
        row["company_name"],
        (row["avg_citations"], row["avg_kelly_value"]),
        fontsize=8
    )

plt.xlabel("Average Patent Citations")
plt.ylabel("Average Kelly Patent Value")
plt.title("Nokia vs Competitors — Patent Quality")
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("data/nokia_patent_quality.png", dpi=300)
plt.show()

# Nokia Investment Score Comparison

import pandas as pd
import matplotlib.pyplot as plt

scores = pd.read_csv("data/investment_scores.csv")

companies = [
    "Nokia Corporation",
    "Fujitsu Limited",
    "NEC Corporation",
    "Canon Inc.",
    "Hitachi, Ltd.",
    "Microsoft Corporation",
    "Oracle Corporation"
]

comparison_scores = scores[
    scores["company_name"].isin(companies)
].sort_values("investment_score", ascending=True)

colors = [
    "red" if name == "Nokia Corporation" else "steelblue"
    for name in comparison_scores["company_name"]
]

plt.figure(figsize=(11, 6))

plt.barh(
    comparison_scores["company_name"],
    comparison_scores["investment_score"],
    color=colors
)

plt.xlabel("Investment Score")
plt.title("Nokia vs Technology Competitors — Investment Score")
plt.xlim(0, 100)
plt.grid(axis="x", alpha=0.3)

plt.tight_layout()
plt.savefig("data/nokia_investment_score.png", dpi=300)
plt.show()