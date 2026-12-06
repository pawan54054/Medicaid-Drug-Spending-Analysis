
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folder paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"
CHARTS_DIR = BASE_DIR / "charts"

# Create output folders if they do not exist
RESULTS_DIR.mkdir(exist_ok=True)
CHARTS_DIR.mkdir(exist_ok=True)


# Summarize large datasets using chunks
def summarize(file):
    by_drug, by_state = [], []

    for chunk in pd.read_csv(
        file, chunksize=500000, low_memory=False
    ):
        chunk.columns = [
            c.strip().lower().replace(" ", "_")
            for c in chunk.columns
        ]

        # Remove national-total rows
        chunk = chunk[chunk["state"] != "XX"].copy()

        # Standardize drug names
        chunk["product_name"] = (
            chunk["product_name"]
            .astype(str)
            .str.strip()
            .str.upper()
        )

        chunk["product_name"] = (
            chunk["product_name"]
            .str.extract(r"^([A-Z]+)", expand=False)
            .fillna(chunk["product_name"])
        )

        cols = [
            "total_amount_reimbursed",
            "number_of_prescriptions"
        ]

        # Convert required columns to numeric values
        for col in cols:
            chunk[col] = pd.to_numeric(
                chunk[col], errors="coerce"
            )

        by_drug.append(
            chunk.groupby("product_name")[cols].sum()
        )

        by_state.append(
            chunk.groupby("state")[cols].sum()
        )

    drug = pd.concat(by_drug).groupby(level=0).sum()
    state = pd.concat(by_state).groupby(level=0).sum()

    return drug, state


# Load datasets
print("Processing 2022 dataset...")
drug22, state22 = summarize(
    DATA_DIR / "sdud_2022.csv"
)

print("Processing 2024 dataset...")
drug24, state24 = summarize(
    DATA_DIR / "sdud_2024.csv"
)


# 1. Top 10 drugs by spending in 2024
top10 = drug24.sort_values(
    "total_amount_reimbursed",
    ascending=False
).head(10).copy()

top10["spend_million"] = (
    top10["total_amount_reimbursed"] / 1e6
).round(1)

top10["share_pct"] = (
    top10["total_amount_reimbursed"]
    / drug24["total_amount_reimbursed"].sum()
    * 100
).round(1)

print("\nTOP 10 DRUGS 2024")
print(top10[
    [
        "spend_million",
        "share_pct",
        "number_of_prescriptions"
    ]
])

top10.to_csv(RESULTS_DIR / "top10.csv")


# 2. Drug spending growth: 2022 vs. 2024
both = drug22.join(
    drug24,
    how="inner",
    lsuffix="_22",
    rsuffix="_24"
)

# Include drugs with more than $10 million
# spending in 2022 and positive prescription counts
both = both[
    (both["total_amount_reimbursed_22"] > 10_000_000)
    & (both["number_of_prescriptions_22"] > 0)
    & (both["number_of_prescriptions_24"] > 0)
].copy()

both["spend_growth_pct"] = (
    (
        both["total_amount_reimbursed_24"]
        / both["total_amount_reimbursed_22"]
        - 1
    ) * 100
).round(1)

both["rx_growth_pct"] = (
    (
        both["number_of_prescriptions_24"]
        / both["number_of_prescriptions_22"]
        - 1
    ) * 100
).round(1)

both["spend_per_rx_22"] = (
    both["total_amount_reimbursed_22"]
    / both["number_of_prescriptions_22"]
).round(2)

both["spend_per_rx_24"] = (
    both["total_amount_reimbursed_24"]
    / both["number_of_prescriptions_24"]
).round(2)

growth = both.sort_values(
    "spend_growth_pct",
    ascending=False
).head(10)

print("\nFASTEST GROWING DRUGS (2022 to 2024)")
print(growth[
    [
        "spend_growth_pct",
        "rx_growth_pct",
        "spend_per_rx_22",
        "spend_per_rx_24"
    ]
])

growth.to_csv(RESULTS_DIR / "growth.csv")


# 3. Top 5 states by spending in 2024
states = state24.sort_values(
    "total_amount_reimbursed",
    ascending=False
).head(5).copy()

states["spend_billion"] = (
    states["total_amount_reimbursed"] / 1e9
).round(2)

states["share_pct"] = (
    states["total_amount_reimbursed"]
    / state24["total_amount_reimbursed"].sum()
    * 100
).round(1)

print("\nTOP 5 STATES 2024")
print(states[["spend_billion", "share_pct"]])

states.to_csv(RESULTS_DIR / "top_states.csv")


# 4. Chart: Top 10 drugs by spending
t = top10.sort_values("total_amount_reimbursed")

plt.figure(figsize=(8, 5))

plt.barh(
    t.index,
    t["spend_million"],
    color="#1f6feb"
)

plt.xlabel("Total reimbursed, USD million")
plt.title("Top 10 Drugs by Medicaid Spending, 2024")
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart_top10.png",
    dpi=200
)

plt.close()


# 5. Chart: Spending vs. prescription growth
g = growth.sort_values("spend_growth_pct")

y = list(range(len(g)))

plt.figure(figsize=(10, 6))

plt.barh(
    [i - 0.2 for i in y],
    g["spend_growth_pct"],
    height=0.4,
    color="#e8590c",
    label="Spend growth %"
)

plt.barh(
    [i + 0.2 for i in y],
    g["rx_growth_pct"],
    height=0.4,
    color="#1f6feb",
    label="Prescription growth %"
)

plt.yticks(y, g.index)
plt.xlabel("Growth 2022 to 2024, %")
plt.title("Fastest Growing Drugs: Spend vs Prescriptions")
plt.legend()
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "chart_growth.png",
    dpi=200
)

plt.close()


# Completion message
print("\nAnalysis completed successfully!")

print("\nResults saved:")
print("results/top10.csv")
print("results/growth.csv")
print("results/top_states.csv")

print("\nCharts saved:")
print("charts/chart_top10.png")
print("charts/chart_growth.png")
