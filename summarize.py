import pandas as pd
from pathlib import Path

PARQUET_DIR = Path("parquet")
OUT_DIR = Path("summary")
OUT_DIR.mkdir(exist_ok=True)

print("Scanning parquet files...")

# ------------------------
# Load all parquet files
# ------------------------
dfs = []
for f in sorted(PARQUET_DIR.glob("*.parquet")):
    print("Reading", f.name)
    df = pd.read_parquet(
        f,
        columns=["Arrival_Date", "Commodity", "Market", "Modal_Price"]
    )
    dfs.append(df)

data = pd.concat(dfs, ignore_index=True)

# ------------------------
# Basic cleaning
# ------------------------
data = data.dropna(subset=["Arrival_Date", "Commodity", "Market", "Modal_Price"])
data["Arrival_Date"] = pd.to_datetime(data["Arrival_Date"], errors="coerce")
data = data.dropna(subset=["Arrival_Date"])
data["Modal_Price"] = pd.to_numeric(data["Modal_Price"], errors="coerce")
data = data.dropna(subset=["Modal_Price"])

data["Year"] = data["Arrival_Date"].dt.year
data["Month"] = data["Arrival_Date"].dt.to_period("M")

print("Total cleaned rows:", len(data))

# ========================
# 1️⃣ GLOBAL SUMMARY
# ========================
global_summary = pd.DataFrame([{
    "total_rows": len(data),
    "total_commodities": data["Commodity"].nunique(),
    "total_markets": data["Market"].nunique(),
    "start_date": data["Arrival_Date"].min().date(),
    "end_date": data["Arrival_Date"].max().date(),
    "total_years": data["Year"].nunique()
}])

global_summary.to_csv(OUT_DIR / "summary_global.csv", index=False)

# ========================
# 2️⃣ YEARLY SUMMARY
# ========================
yearly_summary = (
    data
    .groupby("Year")
    .agg(
        rows=("Modal_Price", "count"),
        commodities=("Commodity", "nunique"),
        markets=("Market", "nunique"),
        avg_price=("Modal_Price", "mean"),
        min_price=("Modal_Price", "min"),
        max_price=("Modal_Price", "max")
    )
    .reset_index()
    .sort_values("Year")
)

yearly_summary.to_csv(OUT_DIR / "summary_yearly.csv", index=False)

# ========================
# 3️⃣ COMMODITY–MARKET SUMMARY
# ========================
cm_summary = (
    data
    .groupby(["Commodity", "Market"])
    .agg(
        start_year=("Year", "min"),
        end_year=("Year", "max"),
        total_years=("Year", "nunique"),
        total_months=("Month", "nunique"),
        avg_price=("Modal_Price", "mean")
    )
    .reset_index()
    .sort_values(["total_months", "total_years"], ascending=False)
)

cm_summary.to_csv(OUT_DIR / "summary_commodity_market.csv", index=False)

print("\n✅ SUMMARY FILES CREATED:")
print(" - summary/summary_global.csv")
print(" - summary/summary_yearly.csv")
print(" - summary/summary_commodity_market.csv")
