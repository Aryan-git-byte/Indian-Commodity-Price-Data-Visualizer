# Indian Commodity Price Data Visualizer

A Python-based data analysis toolkit for exploring and visualizing daily commodity prices across Indian markets. This project processes historical agricultural commodity price data, converts it to efficient formats, generates statistical summaries, and provides interactive exploratory data analysis (EDA) tools.

## 📊 Dataset

This project uses the **Daily Commodity Prices India** dataset curated by **Manas Khandelwal**.

### Download the Dataset

📥 **[Download from Kaggle](https://www.kaggle.com/datasets/khandelwalmanas/daily-commodity-prices-india)**

**Dataset Credit:** [Manas Khandelwal](https://www.kaggle.com/khandelwalmanas)

### Dataset Information

- **Time Period:** 2001-2025
- **Coverage:** Multiple agricultural commodities across various markets in India
- **Data Points:** Arrival dates, commodity names, market locations, min/max/modal prices

## 📁 Project Structure

```
commodity-price-visualizer/
├── csv/                          # Raw CSV files (2001.csv to 2025.csv)
├── parquet/                      # Converted Parquet files (efficient storage)
├── summary/                      # Generated summary statistics
│   ├── summary_global.csv       # Overall dataset statistics
│   ├── summary_yearly.csv       # Year-wise aggregations
│   └── summary_commodity_market.csv  # Commodity-market combinations
├── convert_to_parquet.py        # CSV to Parquet conversion script
├── summarize.py                 # Generate statistical summaries
└── eda_plots.py                 # Interactive EDA and visualization tool
```

## 🚀 Getting Started

### Prerequisites

- Python 3.7+
- pip (Python package manager)

### Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/yourusername/commodity-price-visualizer.git
   cd commodity-price-visualizer
   ```

2. **Install required packages:**

   ```bash
   pip install pandas matplotlib pyarrow
   ```

3. **Download the dataset:**
   - Visit [Kaggle Dataset Page](https://www.kaggle.com/datasets/khandelwalmanas/daily-commodity-prices-india)
   - Download the CSV files (2001.csv to 2025.csv)
   - Place them in the `csv/` directory

## 📖 Usage

### Step 1: Convert CSV to Parquet

Convert the raw CSV files to efficient Parquet format for faster processing:

```bash
python convert_to_parquet.py
```

**Features:**

- Converts all CSV files in the `csv/` directory to Parquet format
- Automatically fixes date formatting (`Arrival_Date`)
- Converts price columns to numeric types
- Stores optimized files in the `parquet/` directory

### Step 2: Generate Summary Statistics

Create comprehensive statistical summaries of the dataset:

```bash
python summarize.py
```

**Outputs:**

- `summary/summary_global.csv` - Total rows, commodities, markets, date ranges
- `summary/summary_yearly.csv` - Year-wise statistics (rows, prices, commodities)
- `summary/summary_commodity_market.csv` - Commodity-market combinations with temporal coverage

### Step 3: Interactive EDA and Visualization

Explore specific commodities and markets with interactive plots:

```bash
python eda_plots.py
```

**Features:**

- **Year Range Selection:** Analyze specific time periods (e.g., `2015` or `2015-2020`)
- **Commodity Selection:** Choose from available commodities in the dataset
- **Market Selection:** Filter by specific market locations
- **Monthly Aggregation:** Automatically aggregates daily prices to monthly medians
- **Visualization:** Generates time-series plots with matplotlib

**Example Workflow:**

```
Enter year or range (e.g. 2005 or 2005-2015): 2015-2020
Select Commodity: [Choose from list]
Select Market: [Choose from list]
```

## 📈 Data Processing Pipeline

1. **Data Loading:** Reads CSV files with low memory mode
2. **Date Parsing:** Converts `Arrival_Date` to datetime (day-first format)
3. **Price Normalization:** Converts `Min_Price`, `Max_Price`, `Modal_Price` to float
4. **Data Cleaning:** Removes null values and invalid entries
5. **Aggregation:** Daily → Monthly median price calculation
6. **Visualization:** Time-series plots with trend analysis

## 🛠️ Technical Details

### Data Processing

- **Format Conversion:** CSV → Parquet (10x+ compression, faster reads)
- **Date Handling:** `pd.to_datetime` with `dayfirst=True` for Indian date formats
- **Missing Data:** `errors='coerce'` for graceful handling of invalid entries

### Aggregation Logic

```python
# Daily median (one price per day)
# Then monthly aggregation for trend analysis
```

## 📊 Key Insights

The dataset enables analysis of:

- ✅ Price trends across 25 years (2001-2025)
- ✅ Seasonal variations in commodity prices
- ✅ Regional price differences across Indian markets
- ✅ Long-term agricultural market patterns

## 🤝 Contributing

Contributions are welcome! Feel free to:

- Report bugs or issues
- Suggest new features or analyses
- Submit pull requests with improvements

## 📝 License

This project code is open source and available for use.

### Dataset License

The dataset is licensed under the **Government Open Data License - India (GODL-India)**.

- **License:** [Government Open Data License - India (GODL-India)](https://www.data.gov.in/Godl)
- **Dataset Source:** [Daily Commodity Prices India on Kaggle](https://www.kaggle.com/datasets/khandelwalmanas/daily-commodity-prices-india)

The GODL-India license allows for free use, modification, and distribution of government data for any purpose, including commercial use, subject to attribution requirements.

## 🙏 Acknowledgments

- **Dataset Creator:** [Manas Khandelwal](https://www.kaggle.com/khandelwalmanas) for curating and maintaining the Daily Commodity Prices India dataset
- **Data Source:** [Kaggle](https://www.kaggle.com/datasets/khandelwalmanas/daily-commodity-prices-india)

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

---

**Note:** This is a data analysis project for educational and research purposes. The dataset covers agricultural commodity prices across Indian markets from 2001 to 2025.
