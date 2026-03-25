import pandas as pd
import os

file_path = r'c:\Users\ASUS\Documents\.Benny\project\.CookPal\data\recipes\resep_indo_1500.csv'
output_path = r'c:\Users\ASUS\Documents\.Benny\project\.CookPal\data\recipes\resep_indo_cleaned.csv'

try:
    df = pd.read_csv(file_path)
    df_cleaned = df.drop_duplicates(subset=['Title', 'Ingredients'], keep='first')
    
    # Trim whitespace
    for col in df_cleaned.columns:
        if df_cleaned[col].dtype == 'object':
            df_cleaned[col] = df_cleaned[col].astype(str).str.strip()
            
    # Category lowercase
    if 'Category' in df_cleaned.columns:
        df_cleaned['Category'] = df_cleaned['Category'].str.lower()
        
    # Save cleaned version
    df_cleaned.to_csv(output_path, index=False)
    
    print(f"Original Row Count: {len(df)}")
    print(f"Cleaned Row Count: {len(df_cleaned)}")
    print(f"Duplicates removed: {len(df) - len(df_cleaned)}")
    print(f"Saved to: {output_path}")

except Exception as e:
    print(f"Error during cleaning: {e}")
