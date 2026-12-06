# Medicaid Drug Spending Analysis (2022 vs. 2024)

## Project Overview

This project analyzes Medicaid drug spending using publicly available CMS State Drug Utilization Data. The objective is to identify key pharmaceutical spending trends, major growth drivers, and the impact of prescription volume and spending per prescription.

The analysis focuses particularly on GLP-1 therapies, including Ozempic, Wegovy, and Mounjaro.

## Business Objectives

- Identify the highest-spending pharmaceutical products.
- Compare Medicaid drug spending between 2022 and 2024.
- Identify major contributors to spending growth.
- Differentiate volume-driven growth from changes in spending per prescription.
- Translate analytical findings into actionable business insights.

## Tools and Technologies

- Python
- Pandas
- Matplotlib
- Microsoft Excel
- Git and GitHub
- Microsoft PowerPoint

## Dataset

**Source:** Centers for Medicare & Medicaid Services (CMS)

**Dataset:** State Drug Utilization Data (SDUD)

**Years analyzed:** 2022 and 2024

**Key variables:**

- Product Name
- State
- Number of Prescriptions
- Total Amount Reimbursed

Dataset link: https://www.medicaid.gov/medicaid/prescription-drugs/state-drug-utilization-data/index.html

Raw datasets are not included in this repository due to their large file sizes.

## Methodology

1. Imported CMS datasets using Python and Pandas.
2. Cleaned and standardized the data.
3. Normalized drug names using the first word of the product name.
4. Aggregated drug spending and prescription volume.
5. Calculated spending growth between 2022 and 2024.
6. Calculated spending per prescription as a price-related proxy.
7. Identified top-spending drugs and growth contributors.
8. Created visualizations and interpreted business implications.

## Key Findings

- GLP-1 therapies emerged as major contributors to Medicaid drug spending growth.
- Increased prescription volume was an important factor in GLP-1 spending growth.
- Spending per prescription helped distinguish utilization growth from changes in average reimbursement.
- State-level analysis provided insights into geographical spending patterns.

## Data Visualizations

### Top 10 Drugs by Spending

![Top 10 Drugs](charts/chart_top10.png)

### Drug Spending Growth

![Spending Growth](charts/chart_growth.png)

## Business Implications — So What?

- **Demand forecasting:** Prescription volume trends can support pharmaceutical demand forecasting.
- **Market access:** Medicaid coverage policies can influence patient access and drug utilization.
- **Commercial strategy:** Identifying high-growth therapies can support market opportunity assessment.
- **Budget planning:** Understanding spending drivers can help healthcare organizations anticipate financial pressures.

## Why GLP-1 Prescription Volume Grew

Potential growth drivers include:

- Expanded clinical indications for weight management.
- Increased patient demand and adoption of GLP-1 therapies.
- Expanded Medicaid coverage in some states.

## Repository Structure

- `analysis.py` — Main data analysis script
- `check.py` — Supporting Python script
- `data/` — Dataset information
- `charts/` — Data visualizations
- `results/` — Processed analytical results
- `presentation/` — Five-slide business presentation
- `requirements.txt` — Python dependencies

## How to Run the Project

1. Clone this repository.
2. Download the 2022 and 2024 datasets from the official CMS website.
3. Place the datasets inside the data folder.
4. Install dependencies using `pip install -r requirements.txt`.
5. Run the analysis using `python analysis.py`.

## Limitations

- The analysis compares 2022 and 2024 and does not include 2023.
- Spending per prescription is a proxy for price and does not represent the actual net drug price.
- Drug name normalization may introduce grouping errors.
- Observed spending trends do not establish causal relationships.

## Conclusion

This project demonstrates the application of Python-based data analysis to pharmaceutical business problems, combining data processing, visualization, analytical reasoning, and business communication to generate meaningful healthcare insights.

## Author

**Pawan Shendge**

B.Tech — Electronics and Telecommunication Engineering

Interests: Data Analytics, Python, Healthcare Analytics and Business Intelligence.
