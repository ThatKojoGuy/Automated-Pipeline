import io
from pathlib import Path
import pandas as pd

def load_raw_data(file_path: Path) -> pd.DataFrame:
    if not file_path.exists():
        raise FileNotFoundError(f"Source file not found at: {file_path}")

    print(f"Loading data from {file_path}...")

    with open(file_path, "r", encoding="utf-8") as f:
        # Strip whitespace and a single layer of wrapping quotes from each line
        lines = [line.strip().strip('"') for line in f]

    df = pd.read_csv(io.StringIO("\n".join(lines)), skipinitialspace=True)
    df.columns = df.columns.str.strip()
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Cleans raw sales transaction data."""
    df = df.copy()

    # 1. Clean string columns safely if they exist in the dataframe
    text_cols = ["transaction_id", "customer_id", "category"]
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].fillna("").astype(str).str.strip()

    # 2. Standardize category naming
    if "category" in df.columns:
        df["category"] = df["category"].str.title()

    # 3. Clean and validate 'amount'
    if "amount" in df.columns:
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
        df = df[df["amount"] > 0]  # Keep only positive numbers

    # 4. Convert timestamp to proper datetime format
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    print(f"Data cleaned successfully. Retained {len(df)} valid records.")
    return df


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    input_path = project_root / "data" / "raw_sales.csv"

    try:
        raw_df = load_raw_data(input_path)
        cleaned_df = clean_data(raw_df)

        print("\n--- Sample Cleaned Output ---")
        print(cleaned_df)

    except Exception as e:
        print(f"Pipeline error: {e}")