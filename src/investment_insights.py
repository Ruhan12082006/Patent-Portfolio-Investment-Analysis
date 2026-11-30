import pandas as pd

# Load original cleaned patent data
df = pd.read_csv("data/patent_data_cleaned.csv")

# Remove missing company names
df = df.dropna(subset=["company_name"])
df = df[df["company_name"].str.strip() != ""]

# Calculate company-level metrics directly
insights = df.groupby("company_name").agg(
    total_patents=("patent_id", "count"),
    avg_citations=("cite_count", "mean"),
    avg_kogan_value=("kogan_etal_val", "mean"),
    avg_kelly_value=("kelly_etal_val_10", "mean")
).reset_index()

print("\n--- COMPANY INVESTMENT OVERVIEW ---")
print(insights.head(10).round(2).to_string(index=False))


# Focus on companies with at least 10 patents
qualified = insights[insights["total_patents"] >= 10].copy()

# Rank by patent portfolio size
top_portfolios = qualified.sort_values(
    "total_patents", ascending=False
).head(10)

# Rank by average citations
top_citations = qualified.dropna(
    subset=["avg_citations"]
).sort_values(
    "avg_citations", ascending=False
).head(10)

# Rank by average patent valuation
top_valuations = qualified.dropna(
    subset=["avg_kelly_value"]
).sort_values(
    "avg_kelly_value", ascending=False
).head(10)

print("\n--- TOP 10 PATENT PORTFOLIOS ---")
print(top_portfolios[
    ["company_name", "total_patents"]
].to_string(index=False))

print("\n--- TOP 10 BY CITATION IMPACT ---")
print(top_citations[
    ["company_name", "total_patents", "avg_citations"]
].round(2).to_string(index=False))

print("\n--- TOP 10 BY KELLY PATENT VALUE ---")
print(top_valuations[
    ["company_name", "total_patents", "avg_kelly_value"]
].round(3).to_string(index=False))

# Export investment rankings
top_portfolios.to_csv(
    "data/top_patent_portfolios.csv", index=False
)

top_citations.to_csv(
    "data/top_citation_companies.csv", index=False
)

top_valuations.to_csv(
    "data/top_valued_companies.csv", index=False
)

print("\nInvestment ranking files exported successfully!")

# Create comparative investment score

score_data = insights[
    insights["total_patents"] >= 10
].dropna(
    subset=[
        "avg_citations",
        "avg_kelly_value"
    ]
).copy()
# Calculate percentile rankings
score_data["patent_score"] = (
    score_data["total_patents"].rank(pct=True) * 100
)

score_data["citation_score"] = (
    score_data["avg_citations"].rank(pct=True) * 100
)

score_data["valuation_score"] = (
    score_data["avg_kelly_value"].rank(pct=True) * 100
)

# Calculate weighted investment score
score_data["investment_score"] = (
    score_data["patent_score"] * 0.30
    + score_data["citation_score"] * 0.30
    + score_data["valuation_score"] * 0.40
)

# Rank companies
score_data = score_data.sort_values(
    "investment_score", ascending=False
)

print("\n--- TOP 15 COMPANIES BY INVESTMENT SCORE ---")

print(
    score_data[
        [
            "company_name",
            "total_patents",
            "avg_citations",
            "avg_kelly_value",
            "investment_score"
        ]
    ].head(15).round(2).to_string(index=False)
)

# Export investment scores
score_data.to_csv(
    "data/investment_scores.csv",
    index=False
)