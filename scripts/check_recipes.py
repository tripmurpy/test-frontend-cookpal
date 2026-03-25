import pandas as pd
import os

file_path = r'c:\Users\ASUS\Documents\.Benny\project\.CookPal\data\recipes\resep_indo_1500.csv'

try:
    df = pd.read_csv(file_path)
    print(f"Total rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    
    # Check for duplicates
    duplicates = df.duplicated().sum()
    print(f"Duplicate rows: {duplicates}")
    
    # Check for missing values
    missing = df.isnull().sum()
    print("Missing values per column:")
    print(missing)
    
    # Check for empty strings in Title, Ingredients, Steps
    for col in ['Title', 'Ingredients', 'Steps']:
        empty_str = (df[col] == '').sum()
        print(f"Empty strings in {col}: {empty_str}")
        
    # Check one row for delimiter consistency
    first_row = df.iloc[0]
    print("\nFirst row sample:")
    print(f"Title: {first_row['Title']}")
    print(f"Ingredients count (split by --): {len(str(first_row['Ingredients']).split('--'))}")
    print(f"Steps count (split by --): {len(str(first_row['Steps']).split('--'))}")

except Exception as e:
    print(f"Error: {e}")
