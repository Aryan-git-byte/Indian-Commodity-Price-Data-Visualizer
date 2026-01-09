import pandas as pd
from pathlib import Path
import sys


def convert_all_csvs_to_parquet(csv_dir: Path, out_dir: Path):
    """Convert all .csv files in csv_dir to parquet files in out_dir.

    - csv_dir: directory containing CSV files
    - out_dir: target directory for parquet files
    """
    csv_dir = csv_dir.resolve()
    out_dir = out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    csv_files = sorted(csv_dir.glob("*.csv"))
    if not csv_files:
        print(f"No CSV files found in {csv_dir}")
        return

    for csv_file in csv_files:
        out_file = out_dir / f"{csv_file.stem}.parquet"
        print(f"Reading: {csv_file}")
        try:
            df = pd.read_csv(csv_file, low_memory=False)
        except Exception as e:
            print(f"Failed to read {csv_file}: {e}")
            continue

        # ---- Fix date if present ----
        if "Arrival_Date" in df.columns:
            try:
                df["Arrival_Date"] = pd.to_datetime(
                    df["Arrival_Date"], dayfirst=True, errors="coerce"
                )
            except Exception:
                # keep original if conversion fails
                pass

        # ---- Force prices to float if present ----
        for col in ["Min_Price", "Max_Price", "Modal_Price"]:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

        price_cols = [c for c in ["Min_Price",
                                  "Max_Price", "Modal_Price"] if c in df.columns]
        if price_cols:
            print("Dtypes:")
            print(df[price_cols].dtypes)

        print(f"Saving parquet to {out_file}...")
        try:
            df.to_parquet(out_file, index=False)
            print(f"✅ {out_file.name} created successfully")
        except Exception as e:
            print(f"Failed to write {out_file}: {e}")


if __name__ == "__main__":
    # Use the script's directory as the CSV directory (the file lives in the csv folder)
    script_dir = Path(__file__).parent
    csv_dir = script_dir
    out_dir = script_dir.parent / "parquet"

    # Allow optional custom directories via CLI args
    if len(sys.argv) >= 2:
        csv_dir = Path(sys.argv[1])
    if len(sys.argv) >= 3:
        out_dir = Path(sys.argv[2])

    convert_all_csvs_to_parquet(csv_dir, out_dir)
