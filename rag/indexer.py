"""
Indexer: Reads data, chunks it, embeds it, and uploads to Supabase.
This is the main ingestion pipeline for CookPal RAG.

Usage:
  python rag/indexer.py                  # Full pipeline (1000 recipes + all nutrition + all ingredients)
  python rag/indexer.py --recipes 500    # Only 500 recipes
  python rag/indexer.py --only nutrition # Only nutrition data
"""
import csv
import json
import os
import sys
import time
from pathlib import Path

from tqdm import tqdm
from dotenv import load_dotenv

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

load_dotenv(PROJECT_ROOT / ".env")

from core.embeddings import get_embeddings_batch
from rag.chunker import chunk_recipe, chunk_nutrition, chunk_ingredient
from database.supabase_client import get_supabase_client


DATA_DIR = PROJECT_ROOT / "data"
UPLOAD_BATCH_SIZE = 50  # rows per Supabase insert
EMBED_BATCH_SIZE = 64   # texts per embedding batch


def _format_vector(embedding: list[float]) -> str:
    """Format embedding as pgvector-compatible string."""
    return "[" + ",".join(f"{v:.8f}" for v in embedding) + "]"


def upload_chunks_batch(supabase, chunks: list[dict], embeddings: list[list[float]]) -> tuple[int, int]:
    """Upload a batch of chunks with embeddings. Returns (success, failed) count."""
    success = 0
    failed = 0

    rows = []
    for chunk, emb in zip(chunks, embeddings):
        rows.append({
            "content": chunk["content"],
            "metadata": json.dumps(chunk["metadata"], ensure_ascii=False),
            "embedding": _format_vector(emb),
        })

    # Supabase supports batch insert
    try:
        # Insert in sub-batches to avoid payload size limits
        for i in range(0, len(rows), UPLOAD_BATCH_SIZE):
            batch = rows[i:i + UPLOAD_BATCH_SIZE]
            supabase.table("documents").insert(batch).execute()
            success += len(batch)
    except Exception as e:
        # Fallback: try one-by-one
        tqdm.write(f"  ⚠️ Batch insert failed: {e}. Trying one-by-one...")
        for row in rows[success:]:
            try:
                supabase.table("documents").insert(row).execute()
                success += 1
            except Exception as e2:
                failed += 1
                tqdm.write(f"  ❌ Single insert failed: {e2}")

    return success, failed


# ---------------------------------------------------------------------------
# RECIPE INGESTION
# ---------------------------------------------------------------------------

def ingest_recipes(limit: int = 1000) -> dict:
    """
    Ingest recipes from resep_indo_cleaned.csv.
    Each recipe produces 3 chunks (header, ingredients, steps).
    """
    csv_path = DATA_DIR / "recipes" / "resep_indo_cleaned.csv"
    if not csv_path.exists():
        print(f"❌ File not found: {csv_path}")
        return {"total": 0, "success": 0, "failed": 0}

    print(f"\n{'='*60}")
    print(f"📖 INGESTING RECIPES (limit: {limit})")
    print(f"{'='*60}")

    supabase = get_supabase_client()
    stats = {"total": 0, "success": 0, "failed": 0}

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)[:limit]

    # Generate all chunks first
    all_chunks = []
    for i, row in enumerate(rows):
        all_chunks.extend(chunk_recipe(row, i))

    total_chunks = len(all_chunks)
    print(f"  📊 {len(rows)} recipes → {total_chunks} chunks")
    stats["total"] = total_chunks

    # Embed in batches
    print(f"  🧠 Generating embeddings (batch_size={EMBED_BATCH_SIZE})...")
    texts = [c["content"] for c in all_chunks]

    all_embeddings = []
    for i in tqdm(range(0, len(texts), EMBED_BATCH_SIZE), desc="  🔢 Embedding", unit="batch"):
        batch = texts[i:i + EMBED_BATCH_SIZE]
        embeddings = get_embeddings_batch(batch, batch_size=EMBED_BATCH_SIZE)
        all_embeddings.extend(embeddings)

    # Upload in batches
    print(f"  📤 Uploading to Supabase...")
    for i in tqdm(range(0, total_chunks, UPLOAD_BATCH_SIZE), desc="  ☁️  Upload", unit="batch"):
        batch_chunks = all_chunks[i:i + UPLOAD_BATCH_SIZE]
        batch_embeddings = all_embeddings[i:i + UPLOAD_BATCH_SIZE]
        s, f = upload_chunks_batch(supabase, batch_chunks, batch_embeddings)
        stats["success"] += s
        stats["failed"] += f

    print(f"  ✅ Recipes done: {stats['success']}/{stats['total']} chunks uploaded")
    return stats


# ---------------------------------------------------------------------------
# NUTRITION INGESTION
# ---------------------------------------------------------------------------

def ingest_nutrition(limit: int = None) -> dict:
    """Ingest nutrition data from gizi_indo_450_cleaned.csv."""
    csv_path = DATA_DIR / "nutrition" / "gizi_indo_450_cleaned.csv"
    if not csv_path.exists():
        print(f"❌ File not found: {csv_path}")
        return {"total": 0, "success": 0, "failed": 0}

    print(f"\n{'='*60}")
    print(f"🥗 INGESTING NUTRITION DATA")
    print(f"{'='*60}")

    supabase = get_supabase_client()
    stats = {"total": 0, "success": 0, "failed": 0}

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        if limit:
            rows = rows[:limit]

    all_chunks = []
    for i, row in enumerate(rows):
        all_chunks.extend(chunk_nutrition(row, i))

    total_chunks = len(all_chunks)
    print(f"  📊 {len(rows)} nutrition items → {total_chunks} chunks")
    stats["total"] = total_chunks

    texts = [c["content"] for c in all_chunks]

    print(f"  🧠 Generating embeddings...")
    all_embeddings = []
    for i in tqdm(range(0, len(texts), EMBED_BATCH_SIZE), desc="  🔢 Embedding", unit="batch"):
        batch = texts[i:i + EMBED_BATCH_SIZE]
        embeddings = get_embeddings_batch(batch, batch_size=EMBED_BATCH_SIZE)
        all_embeddings.extend(embeddings)

    print(f"  📤 Uploading to Supabase...")
    for i in tqdm(range(0, total_chunks, UPLOAD_BATCH_SIZE), desc="  ☁️  Upload", unit="batch"):
        batch_chunks = all_chunks[i:i + UPLOAD_BATCH_SIZE]
        batch_embeddings = all_embeddings[i:i + UPLOAD_BATCH_SIZE]
        s, f = upload_chunks_batch(supabase, batch_chunks, batch_embeddings)
        stats["success"] += s
        stats["failed"] += f

    print(f"  ✅ Nutrition done: {stats['success']}/{stats['total']} chunks uploaded")
    return stats


# ---------------------------------------------------------------------------
# INGREDIENT INGESTION
# ---------------------------------------------------------------------------

def ingest_ingredients(limit: int = None) -> dict:
    """Ingest ingredient data from indonesian_food.json."""
    json_path = DATA_DIR / "ingredients" / "indonesian_food.json"
    if not json_path.exists():
        print(f"❌ File not found: {json_path}")
        return {"total": 0, "success": 0, "failed": 0}

    print(f"\n{'='*60}")
    print(f"🧅 INGESTING INGREDIENTS DATA")
    print(f"{'='*60}")

    supabase = get_supabase_client()
    stats = {"total": 0, "success": 0, "failed": 0}

    with open(json_path, "r", encoding="utf-8") as f:
        items = json.load(f)
        if limit:
            items = items[:limit]

    all_chunks = []
    for i, item in enumerate(items):
        all_chunks.extend(chunk_ingredient(item, i))

    total_chunks = len(all_chunks)
    print(f"  📊 {len(items)} ingredient items → {total_chunks} chunks")
    stats["total"] = total_chunks

    texts = [c["content"] for c in all_chunks]

    print(f"  🧠 Generating embeddings...")
    all_embeddings = []
    for i in tqdm(range(0, len(texts), EMBED_BATCH_SIZE), desc="  🔢 Embedding", unit="batch"):
        batch = texts[i:i + EMBED_BATCH_SIZE]
        embeddings = get_embeddings_batch(batch, batch_size=EMBED_BATCH_SIZE)
        all_embeddings.extend(embeddings)

    print(f"  📤 Uploading to Supabase...")
    for i in tqdm(range(0, total_chunks, UPLOAD_BATCH_SIZE), desc="  ☁️  Upload", unit="batch"):
        batch_chunks = all_chunks[i:i + UPLOAD_BATCH_SIZE]
        batch_embeddings = all_embeddings[i:i + UPLOAD_BATCH_SIZE]
        s, f = upload_chunks_batch(supabase, batch_chunks, batch_embeddings)
        stats["success"] += s
        stats["failed"] += f

    print(f"  ✅ Ingredients done: {stats['success']}/{stats['total']} chunks uploaded")
    return stats


# ---------------------------------------------------------------------------
# FULL PIPELINE
# ---------------------------------------------------------------------------

def run_full_ingestion(recipe_limit: int = 1000):
    """
    Run full ingestion pipeline:
    1. Recipes (1000 first)
    2. Nutrition (all ~1344 items)
    3. Ingredients (all ~200 items)
    """
    print("\n" + "🚀" * 30)
    print("  COOKPAL DATA INGESTION PIPELINE")
    print("🚀" * 30)

    start_time = time.time()
    all_stats = {}

    # Step 1: Recipes
    all_stats["recipes"] = ingest_recipes(limit=recipe_limit)

    # Step 2: Nutrition (all)
    all_stats["nutrition"] = ingest_nutrition()

    # Step 3: Ingredients (all)
    all_stats["ingredients"] = ingest_ingredients()

    elapsed = time.time() - start_time

    # Summary
    print(f"\n{'='*60}")
    print(f"📋 INGESTION SUMMARY")
    print(f"{'='*60}")

    total_success = 0
    total_failed = 0
    total_chunks = 0

    for category, stats in all_stats.items():
        total_success += stats["success"]
        total_failed += stats["failed"]
        total_chunks += stats["total"]
        status = "✅" if stats["failed"] == 0 else "⚠️"
        print(
            f"  {status} {category.capitalize():15s} "
            f"| {stats['success']:5d}/{stats['total']:5d} chunks "
            f"| {stats['failed']} failed"
        )

    print(f"\n  📊 Total: {total_success}/{total_chunks} chunks uploaded")
    print(f"  ⏱️  Time: {elapsed:.1f}s ({elapsed/60:.1f} min)")
    print(f"  {'✅ ALL DONE!' if total_failed == 0 else f'⚠️ {total_failed} failures'}")

    return all_stats


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="CookPal Data Ingestion")
    parser.add_argument(
        "--recipes", type=int, default=1000,
        help="Number of recipes to ingest (default: 1000)"
    )
    parser.add_argument(
        "--only", choices=["recipes", "nutrition", "ingredients"],
        help="Only ingest a specific data type"
    )
    args = parser.parse_args()

    if args.only == "recipes":
        ingest_recipes(limit=args.recipes)
    elif args.only == "nutrition":
        ingest_nutrition()
    elif args.only == "ingredients":
        ingest_ingredients()
    else:
        run_full_ingestion(recipe_limit=args.recipes)
