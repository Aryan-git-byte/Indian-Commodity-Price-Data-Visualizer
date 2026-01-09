import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import sys

PARQUET_DIR = Path("parquet")

# -------------------------
# Helpers
# -------------------------
def parse_year_input(s):
    s = s.strip()
    if "-" in s:
        a, b = s.split("-")
        return int(a), int(b)
    else:
        y = int(s)
        return y, y

def load_filtered(year_start, year_end):
    parts = []
    for f in sorted(PARQUET_DIR.glob("*.parquet")):
        df = pd.read_parquet(
            f,
            columns=["Arrival_Date", "Commodity", "Market", "Modal_Price"]
        )
        df = df.dropna(subset=["Arrival_Date", "Commodity", "Market", "Modal_Price"])
        df["Arrival_Date"] = pd.to_datetime(df["Arrival_Date"], errors="coerce")
        df = df.dropna(subset=["Arrival_Date"])
        df = df[
            (df["Arrival_Date"].dt.year >= year_start) &
            (df["Arrival_Date"].dt.year <= year_end)
        ]
        if not df.empty:
            parts.append(df)

    if not parts:
        return None

    df = pd.concat(parts, ignore_index=True)
    df["Modal_Price"] = pd.to_numeric(df["Modal_Price"], errors="coerce")
    df = df.dropna(subset=["Modal_Price"])
    return df

def choose_from_list(title, items):
    print(f"\n{title}")
    for i, x in enumerate(items):
        print(f"{i}: {x}")
    idx = int(input("Enter number: "))
    return items[idx]

# -------------------------
# MAIN FLOW
# -------------------------
print("=== Commodity Price EDA (CLI) ===")

# 1️⃣ Year / range
year_input = input("Enter year or range (e.g. 2005 or 2005-2015): ")
y1, y2 = parse_year_input(year_input)

print(f"\nLoading data for years {y1}–{y2} ...")
df = load_filtered(y1, y2)

if df is None or df.empty:
    print("❌ No data in this year range.")
    sys.exit(0)

print(f"Loaded rows: {len(df)}")

# 2️⃣ Commodity selection
commodities = sorted(df["Commodity"].unique())
commodity = choose_from_list("Select Commodity:", commodities)

# 3️⃣ Market selection
markets = sorted(df[df["Commodity"] == commodity]["Market"].unique())
market = choose_from_list(f"Select Market for {commodity}:", markets)

# 4️⃣ Filter final data
data = df[
    (df["Commodity"] == commodity) &
    (df["Market"] == market)
].copy()

print("\nRaw rows:", len(data))

if len(data) < 10:
    print("❌ Too little data. Rejecting this combo.")
    sys.exit(0)

# 5️⃣ Daily → Monthly aggregation (FIXED)

# create explicit date column FIRST
data["Date"] = data["Arrival_Date"].dt.normalize()

# daily median (one price per day)
daily = (
    data
    .groupby("Date", as_index=False)["Modal_Price"]
    .median()
)

# monthly aggregation
daily["Month"] = daily["Date"].dt.to_period("M")

monthly = (
    daily
    .groupby("Month", as_index=False)["Modal_Price"]
    .median()
)

monthly["Month"] = monthly["Month"].dt.to_timestamp()

print("Monthly points:", len(monthly))

if len(monthly) < 12:
    print("❌ Less than 12 monthly points → NOT model-worthy.")
    print(monthly)
    sys.exit(0)


# 6️⃣ Plot
plt.figure(figsize=(14,6))
plt.plot(monthly["Month"], monthly["Modal_Price"], marker="o")
plt.title(f"{commodity} – {market} ({y1}–{y2}, Monthly Median)")
plt.xlabel("Month")
plt.ylabel("Modal Price")
plt.grid(True)
plt.tight_layout()
plt.show()
