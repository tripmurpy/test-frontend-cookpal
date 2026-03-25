import pandas as pd
import re

file_path = r'c:\Users\ASUS\Documents\.Benny\project\.CookPal\data\nutrition\gizi_indo_450.csv'
df = pd.read_csv(file_path)

# 1. Strip whitespace from columns
df['nama'] = df['nama'].str.strip()
df['gambar'] = df['gambar'].str.strip()

# 2. Check for missing values - fill with 0 or empty string as appropriate
df['energi'] = df['energi'].fillna(0)
df['protein'] = df['protein'].fillna(0)
df['lemak'] = df['lemak'].fillna(0)
df['karbohidrat'] = df['karbohidrat'].fillna(0)
df['nama'] = df['nama'].fillna('Unknown')
df['gambar'] = df['gambar'].fillna('')

# 3. Handle casing for 'nama' - let's make it consistent (e.g., Sentence Case)
df['nama'] = df['nama'].str.capitalize()

# 4. Filter out rows where common nutrition values are all 0 (might be placeholders)
# Except for some specific ones that are actually valid (like Agar-agar has 0 except lemak 0.2, but Energi is 0? 
# Looking at the data, Agar-agar was: 0,0,0.2,0 which is weird. 
# But let's keep it for now unless it's obviously junk.)

# 5. URL sanity check (very basic)
def clean_url(url):
    if not url: return ""
    # Remove things like " (1200×900) (wikimedia.org)" which was seen in line 782
    url = re.sub(r'\s+.*$', '', url)
    if not url.startswith('http'):
        return ""
    return url

df['gambar'] = df['gambar'].apply(clean_url)

# 6. Check for duplicates in 'nama'
duplicates = df[df.duplicated('nama', keep=False)]
if not duplicates.empty:
    print(f"Found {len(duplicates)} duplicate names. Keeping only the first one.")
    df = df.drop_duplicates('nama', keep='first')

# 7. Sort by id_food (or just re-index if needed)
df = df.sort_values('id_food').reset_index(drop=True)

# Save the cleaned data
output_path = r'c:\Users\ASUS\Documents\.Benny\project\.CookPal\data\nutrition\gizi_indo_450_cleaned.csv'
df.to_csv(output_path, index=False)
print(f"Cleaned data saved to {output_path}")
print(f"Total rows after cleaning: {len(df)}")
