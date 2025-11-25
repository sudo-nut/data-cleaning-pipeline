import pandas as pd
import os

# Load raw data
RAW_FILE = "data/raw.csv"
OUTPUT_FILE = "output/cleaned.parquet"

# Ensure output folder exists
os.makedirs("output", exist_ok=True)

# Read CSV
df = pd.read_csv(RAW_FILE)

# Standardize column names
df.columns = (
    df.columns.str.lower()
              .str.strip()
              .str.replace(" ", "_")
              .str.replace("[^a-zA-Z0-9_]", "", regex=True)
)

# Drop duplicates
df.drop_duplicates(inplace=True)

# Fill missing values
# df.fillna(method="ffill", inplace=True)
df.ffill(inplace=True)


# Export to Parquet
df.to_parquet(OUTPUT_FILE)

print("✅ Data cleaning complete! File saved to:", OUTPUT_FILE)
