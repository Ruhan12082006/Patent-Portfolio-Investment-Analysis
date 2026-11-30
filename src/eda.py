
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("data/patent_data_cleaned.csv")

# 1. Patents by application year
patents_per_year = df.groupby("app_year")["patent_id"].count()

print("\n--- PATENTS BY YEAR ---")
print(patents_per_year)

patents_per_year.plot(kind="bar", figsize=(12, 5))
plt.title("Patent Applications by Year")
plt.xlabel("Application Year")
plt.ylabel("Number of Patents")
plt.tight_layout()
plt.show()


# 2. Top 10 technology areas
top_technologies = df["primary_cpc"].value_counts().head(10)

print("\n--- TOP 10 TECHNOLOGY AREAS ---")
print(top_technologies)

top_technologies.plot(kind="bar", figsize=(12, 5))
plt.title("Top 10 Patent Technology Areas")
plt.xlabel("CPC Classification")
plt.ylabel("Number of Patents")
plt.tight_layout()
plt.show()
