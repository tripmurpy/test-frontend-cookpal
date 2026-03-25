import os
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from supabase import create_client, Client
from dotenv import load_dotenv
from tqdm import tqdm
import json

# Load environment variables
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "BAAI/bge-m3")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY must be set in .env")
    exit(1)

# Initialize Supabase client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# Initialize Embedding Model
print(f"Loading model: {EMBEDDING_MODEL}...")
model = SentenceTransformer(EMBEDDING_MODEL)

def ingest_nutrition(file_path: str):
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    df = pd.read_csv(file_path)
    print(f"Ingesting {len(df)} nutrition records...")
    
    batch_size = 50
    for i in tqdm(range(0, len(df), batch_size)):
        batch = df.iloc[i:i+batch_size]
        records = []
        
        # Prepare content strings for batch encoding
        contents = []
        for _, row in batch.iterrows():
            content = f"Makanan: {row['food_name']}. Energi: {row['energi']} kkal, Protein: {row['protein']} g, Lemak: {row['lemak']} g, Karbohidrat: {row['karbohidrat']} g."
            contents.append(content)
            
        # Generate embeddings in batch
        embeddings = model.encode(contents).tolist()
        
        for idx, (_, row) in enumerate(batch.iterrows()):
            metadata = {
                "type": "nutrition",
                "food_id": str(row['id_food']),
                "food_name": row['food_name'],
                "nutrients": {
                    "energy": float(row['energi']),
                    "protein": float(row['protein']),
                    "fat": float(row['lemak']),
                    "carbs": float(row['karbohidrat'])
                }
            }
            records.append({
                "content": contents[idx],
                "metadata": metadata,
                "embedding": embeddings[idx]
            })
        
        try:
            supabase.table("documents").insert(records).execute()
        except Exception as e:
            print(f"Error inserting batch: {e}")

def ingest_recipes(file_path: str):
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    df = pd.read_csv(file_path)
    print(f"Ingesting {len(df)} recipes...")
    
    batch_size = 10 # Smaller batch for recipes due to content length
    for i in tqdm(range(0, len(df), batch_size)):
        batch = df.iloc[i:i+batch_size]
        records = []
        
        contents = []
        for _, row in batch.iterrows():
            title = str(row['Title'])
            ingredients = str(row['Ingredients'])
            steps = str(row['Steps'])
            content = f"Resep {title}\n\nBahan-bahan:\n{ingredients}\n\nCara Membuat:\n{steps}"
            contents.append(content)
            
        # Generate embeddings in batch
        embeddings = model.encode(contents).tolist()
        
        for idx, (_, row) in enumerate(batch.iterrows()):
            metadata = {
                "type": "recipe",
                "title": str(row['Title']),
                "loves": int(row.get('Loves', 0)) if pd.notnull(row.get('Loves')) else 0
            }
            records.append({
                "content": contents[idx],
                "metadata": metadata,
                "embedding": embeddings[idx]
            })
        
        try:
            supabase.table("documents").insert(records).execute()
        except Exception as e:
            print(f"Error inserting recipe batch: {e}")

if __name__ == "__main__":
    # Path to cleaned data
    nutrition_file = "data/nutrition/gizi_indo_450_cleaned.csv"
    recipes_file = "data/recipes/resep_indo_cleaned.csv"
    
    print("--- Starting Ingestion ---")
    ingest_nutrition(nutrition_file)
    ingest_recipes(recipes_file)
    print("--- Ingestion Completed ---")
