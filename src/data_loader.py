import pandas as pd
from pathlib import Path

def load_placement_data(filepath : str) -> pd.DataFrame:
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"The file {filepath} does not exist.")
    return pd.read_csv(filepath)

def inspect_data(df:pd.DataFrame)->None:
    print("Dataset Shape (rows, columns):", df.shape)
    print("\nColumn Data Types:\n", df.dtypes)
    print("\nMissing Values per Column:\n", df.isnull().sum())
    print("\nTarget Class Balance (status):\n", df["status"].value_counts())

if __name__ == "__main__":
    data_path = "data/placement.csv"
    placement_df = load_placement_data(data_path)
    inspect_data(placement_df)
    
