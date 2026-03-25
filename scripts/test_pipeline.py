"""Quick test: embedding + Supabase upload roundtrip."""
import sys
import json
sys.path.insert(0, ".")

from core.embeddings import get_embedding
from database.supabase_client import get_supabase_client

print("1. Testing embedding...")
emb = get_embedding("Test Nasi Goreng Indonesia")
print(f"   ✅ Embedding OK! Length: {len(emb)}")

print("2. Testing Supabase upload...")
vec_str = "[" + ",".join(f"{v:.8f}" for v in emb) + "]"
sb = get_supabase_client()
result = sb.table("documents").insert({
    "content": "TEST: Nasi Goreng Indonesia",
    "metadata": json.dumps({"test": True, "data_type": "test"}),
    "embedding": vec_str,
}).execute()
row_id = result.data[0]["id"]
print(f"   ✅ Upload OK! ID: {row_id}")

print("3. Cleanup test row...")
sb.table("documents").delete().eq("id", row_id).execute()
print("   ✅ Test row deleted.")

print("\n🚀 Pipeline READY! You can run the full ingestion now.")
