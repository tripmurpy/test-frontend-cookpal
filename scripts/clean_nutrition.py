import pandas as pd
import os

file_path = r'c:\Users\ASUS\Documents\.Benny\project\.CookPal\data\nutrition\gizi_indo_450.csv'
output_path = r'c:\Users\ASUS\Documents\.Benny\project\.CookPal\data\nutrition\gizi_indo_450_cleaned.csv'

try:
    # Read the dataset
    df = pd.read_csv(file_path)
    
    # 1. Drop duplicates by 'nama' (ignoring case)
    df['nama_lower'] = df['nama'].str.strip().str.lower()
    df_cleaned = df.drop_duplicates(subset=['nama_lower'], keep='first').copy()
    df_cleaned.drop(columns=['nama_lower'], inplace=True)
    
    # 2. Trim whitespace for all string columns
    for col in df_cleaned.columns:
        if df_cleaned[col].dtype == 'object':
            df_cleaned[col] = df_cleaned[col].astype(str).str.strip()
            
    # 3. Normalize Name (lowercase first char to title case or just lowercase?)
    # Usually in RAG lowercase is fine for matching
    df_cleaned['nama'] = df_cleaned['nama'].str.lower()
    
    # 4. Handle numeric columns
    numeric_cols = ['energi', 'protein', 'lemak', 'karbohidrat']
    for col in numeric_cols:
        # Convert to numeric, replace non-numeric with 0 or NaN
        df_cleaned[col] = pd.to_numeric(df_cleaned[col], errors='coerce').fillna(0)
        # Round to 1 decimal place
        df_cleaned[col] = df_cleaned[col].round(1)
            
    # Save cleaned version
    df_cleaned.to_csv(output_path, index=False)
    
    print(f"Original Row Count: {len(df)}")
    print(f"Cleaned Row Count: {len(df_cleaned)}")
    print(f"Duplicates removed: {len(df) - len(df_cleaned)}")
    print(f"Saved to: {output_path}")

except Exception as e:
    print(f"Error during cleaning: {e}")
