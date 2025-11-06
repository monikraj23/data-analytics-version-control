"""
data_cleaning.py
Sample data-cleaning script for the assignment.
It creates a small sample DataFrame, performs simple cleaning, and writes output to CSV.

Run:
    python data_cleaning.py
"""

import pandas as pd

def create_sample_data():
    df = pd.DataFrame({
        "name": ["Alice", "Bob", None, "Daisy", "Ethan"],
        "age": [25, 30, 22, None, 28],
        "email": ["alice@example.com", "bob@example.com", "charlie@", None, "ethan@example.com"]
    })
    return df

def clean_data(df):
    # 1. Drop rows where 'name' is missing
    df = df.dropna(subset=["name"]).copy()
    # 2. Fill missing ages with the mean age (rounded)
    mean_age = int(df["age"].mean(skipna=True))
    df["age"] = df["age"].fillna(mean_age).astype(int)
    # 3. Basic email validation: flag obviously invalid emails
    df["email_valid"] = df["email"].apply(lambda e: isinstance(e, str) and "@" in e and "." in e.split("@")[-1])
    return df

def main():
    df = create_sample_data()
    print("Original data:\n", df)
    df_clean = clean_data(df)
    print("\nCleaned data:\n", df_clean)
    df_clean.to_csv("cleaned_sample.csv", index=False)
    print("\nSaved cleaned_sample.csv")

if __name__ == '__main__':
    main()
