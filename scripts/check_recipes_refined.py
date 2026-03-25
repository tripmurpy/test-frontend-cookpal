import pandas as pd
import sys

file_path = r'c:\Users\ASUS\Documents\.Benny\project\.CookPal\data\recipes\resep_indo_1500.csv'

try:
    df = pd.read_csv(file_path)
    print(f"Total Rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    
    # Check for duplicates
    duplicates = df.duplicated().sum()
    print(f"Duplicates: {duplicates}")
    
    # Check for missing values
    missing = df.isnull().sum()
    for col, count in missing.items():
        print(f"Missing in {col}: {count}")
    
    # Check for empty strings in Title, Ingredients, Steps
    for col in ['Title', 'Ingredients', 'Steps']:
        if col in df.columns:
            empty_str = (df[col].astype(str).str.strip() == '').sum()
            print(f"Empty Strings in {col}: {empty_str}")
        
    # Check one row for delimiter consistency
    if not df.empty:
        first_row = df.iloc[0]
        print(f"Sample Title: {first_row['Title']}")
        print(f"Sample Ingredients count: {len(str(first_row['Ingredients']).split('--'))}")
        print(f"Sample Steps count: {len(str(first_row['Steps']).split('--'))}")

except Exception as e:
    print(f"An error occurred: {e}")
