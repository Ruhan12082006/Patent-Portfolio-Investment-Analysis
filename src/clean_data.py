
import pandas as pd

# Load original dataset
df = pd.read_stata("data/patent_data.dta")

# Create a separate working copy
clean_df = df.copy()

# Remove unnecessary spaces from text columns
for col in clean_df.select_dtypes(include="object").columns:
    clean_df[col] = clean_df[col].str.strip()

# Convert empty strings into actual missing values
clean_df = clean_df.replace("", pd.NA)

# Check missing values
print("\n--- MISSING VALUES AFTER CLEANING ---")
print(clean_df.isnull().sum().sort_values(ascending=False).head(15))

# Check company information
print("\n--- COMPANY ANALYSIS ---")
print("Unique named companies:",
      clean_df["company_name"].nunique())

print("Missing company names:",
      clean_df["company_name"].isna().sum())

# Check duplicates
print("\n--- DUPLICATE CHECK ---")
print("Duplicate patent IDs:",
      clean_df["patent_id"].duplicated().sum())

# Save cleaned dataset
clean_df.to_csv("data/patent_data_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("Dataset shape:", clean_df.shape)
