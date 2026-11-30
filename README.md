# Patent Portfolio Investment & Cost Analysis
### Nokia vs Technology Competitors

## Project Overview

This project analyses historical patent portfolios to evaluate patent strength, estimated patent value, and company-level investment indicators.

The main objective is to compare Nokia Corporation with major technology competitors using Python-based data analysis and an interactive Power BI dashboard.

## Key Objectives

- Analyse patent portfolios across companies.
- Identify leading companies by patent count.
- Explore patent citation patterns and estimated patent values.
- Examine historical financial indicators.
- Develop a custom investment scoring model.
- Compare Nokia against Fujitsu, NEC, Canon, and other competitors.

## Dataset

**Source:** [Financial Patent Data – KPSS](https://github.com/KPSS2017/Financial_Patent_Data_public)

- 24,255 patent records
- 67 original columns
- Application years: 2000–2018
- 2,209 companies with identified company names

The dataset includes patent information, citations, company financial indicators, and estimated patent valuation metrics.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Power BI
- SQL (data analysis and database knowledge)

## Project Workflow

1. **Data Inspection:** Examined dataset structure, columns, data types, and missing values.
2. **Data Cleaning:** Standardised company names, handled empty values, and checked duplicate patent IDs.
3. **Exploratory Data Analysis:** Analysed patent trends, technology classifications, and company portfolios.
4. **Company Analysis:** Compared patent counts, citations, estimated patent values, and financial indicators.
5. **Investment Scoring:** Developed a weighted scoring model to rank qualified companies.
6. **Visualisation:** Created Python charts and an interactive Power BI dashboard.

## Investment Scoring Model

A custom weighted scoring model was developed using three indicators:

| Indicator | Weight |
|---|---:|
| Patent Portfolio Size | 30% |
| Average Patent Citations | 30% |
| Average Estimated Kelly Patent Value | 40% |

Companies with at least 10 patents were included.

Each indicator was converted into a percentile-based score before calculating the final weighted score.

**Formula:**

Investment Score = (Patent Score × 0.30) + (Citation Score × 0.30) + (Valuation Score × 0.40)

## Key Findings

- Nokia Corporation achieved **rank #2** in the custom investment scoring model.
- Nokia received an investment score of **86.50/100**.
- Nokia's analysed portfolio contained 92 patents.
- Nokia scored higher than Fujitsu, Canon, and NEC in the final investment ranking.
- Patent application activity in the dataset peaked around 2012 and generally declined afterwards.

## Power BI Dashboard

The dashboard includes:

- Total companies and total patents
- Nokia investment score and patent count
- Top 10 companies by patent portfolio
- Patent applications over time
- Investment score comparison
- Nokia vs competitors patent quality scatter plot

<!-- Add your Power BI dashboard screenshot here -->

## Project Structure

```text
Patent-Portfolio-Investment-Analysis/
│
├── data/
│   ├── patent_data.dta
│   ├── patent_data_cleaned.csv
│   ├── company_analysis.csv
│   ├── company_year_analysis.csv
│   ├── investment_scores.csv
│   └── *.png
│
├── src/
│   ├── inspect_data.py
│   ├── clean_data.py
│   ├── eda.py
│   ├── company_analysis.py
│   ├── visualize_analysis.py
│   └── investment_insights.py
│
└── README.md
```

## Limitations

- The dataset covers historical patent applications from 2000–2018 and does not represent current company performance.
- Some financial and valuation fields contain missing values.
- Patent citations can be influenced by patent age and technology area.
- The investment score is an exploratory analytical model, not a financial recommendation or official company valuation.

## Author

**Ruhan Ghantiwala**

Bachelor's in Computer Applications  
HAMK University of Applied Sciences, Finland

Interested in Data Analytics, Business Intelligence, Python, and investment analysis.