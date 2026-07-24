import pandas as pd
import os

DATA_PATH = "data/raw"

csv_files = [f for f in os.listdir(DATA_PATH) if f.endswith(".csv")]

if not csv_files:
    print("No CSV files found in data/raw/")
else:
    for file in csv_files:
        print("=" * 60)
        print(f"Dataset: {file}")

        file_path = os.path.join(DATA_PATH, file)
        df = pd.read_csv(file_path)

        print("Shape:", df.shape)
        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("=" * 60)
        