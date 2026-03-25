"""
Modular chunker for CookPal data.
Splits recipes, nutrition, and ingredients into semantic chunks.
"""
import hashlib
import random


def _generate_id(text: str) -> str:
    """Generate a deterministic short ID from text."""
    return hashlib.md5(text.encode()).hexdigest()[:12]


def _estimate_difficulty(steps_text: str, ingredients_text: str) -> str:
    """Estimate cooking difficulty based on steps and ingredients count."""
    step_count = steps_text.count("--") + 1
    ingredient_count = ingredients_text.count("--") + 1

    if step_count <= 3 and ingredient_count <= 5:
        return "Mudah"
    elif step_count <= 6 and ingredient_count <= 10:
        return "Sedang"
    else:
        return "Sulit"


def _estimate_cook_time(steps_text: str) -> int:
    """Estimate cooking time in minutes based on steps complexity."""
    step_count = steps_text.count("--") + 1
    # Rough estimate: 8-15 min per step
    base = step_count * 10
    # Add some variance
    return max(15, min(base + random.randint(-5, 10), 180))


def _estimate_rating(loves: int) -> float:
    """Generate a realistic rating based on love count."""
    if loves >= 50:
        return round(random.uniform(4.5, 5.0), 1)
    elif loves >= 20:
        return round(random.uniform(4.0, 4.8), 1)
    elif loves >= 5:
        return round(random.uniform(3.5, 4.5), 1)
    elif loves >= 1:
        return round(random.uniform(3.0, 4.2), 1)
    else:
        return round(random.uniform(2.5, 4.0), 1)


# ---------------------------------------------------------------------------
# RECIPE CHUNKING (Modular: Header, Ingredients, Steps)
# ---------------------------------------------------------------------------

def chunk_recipe(row: dict, row_index: int) -> list[dict]:
    """
    Split one recipe CSV row into 3 modular chunks.
    Each chunk has: content, metadata, chunk_type
    
    Returns list of chunk dicts ready for embedding.
    """
    title = str(row.get("Title", "")).strip()
    ingredients_raw = str(row.get("Ingredients", "")).strip()
    steps_raw = str(row.get("Steps", "")).strip()
    category = str(row.get("Category", "")).strip()
    loves = int(row.get("Loves", 0)) if row.get("Loves") else 0

    # Clean delimiters
    ingredients_clean = ingredients_raw.replace("--", "\n- ").strip()
    if ingredients_clean.startswith("\n- "):
        ingredients_clean = "- " + ingredients_clean[3:]

    steps_clean = steps_raw.replace("--", "\n").strip()

    # Generated metadata
    difficulty = _estimate_difficulty(steps_raw, ingredients_raw)
    cook_time = _estimate_cook_time(steps_raw)
    rating = _estimate_rating(loves)

    recipe_id = f"recipe_{row_index}"

    base_metadata = {
        "recipe_id": recipe_id,
        "title": title,
        "category": category,
        "source": "resep_indo_cleaned.csv",
        "data_type": "recipe",
        "difficulty": difficulty,
        "cook_time_minutes": cook_time,
        "rating": rating,
        "loves": loves,
    }

    chunks = []

    # --- Chunk 1: Header ---
    header_content = (
        f"Resep: {title}\n"
        f"Kategori: {category}\n"
        f"Tingkat Kesulitan: {difficulty}\n"
        f"Estimasi Waktu: {cook_time} menit\n"
        f"Rating: {rating}/5.0"
    )
    chunks.append({
        "content": header_content,
        "metadata": {**base_metadata, "chunk_type": "header"},
    })

    # --- Chunk 2: Ingredients ---
    ingredients_content = (
        f"Bahan-bahan untuk {title}:\n{ingredients_clean}"
    )
    chunks.append({
        "content": ingredients_content,
        "metadata": {**base_metadata, "chunk_type": "ingredients"},
    })

    # --- Chunk 3: Steps ---
    steps_content = (
        f"Langkah-langkah membuat {title}:\n{steps_clean}"
    )
    chunks.append({
        "content": steps_content,
        "metadata": {**base_metadata, "chunk_type": "steps"},
    })

    return chunks


# ---------------------------------------------------------------------------
# NUTRITION CHUNKING (Single chunk per food item)
# ---------------------------------------------------------------------------

def chunk_nutrition(row: dict, row_index: int) -> list[dict]:
    """
    Create a single chunk for one nutrition entry from gizi CSV.
    Columns: id_food, energi, protein, lemak, karbohidrat, nama, gambar
    """
    nama = str(row.get("nama", "")).strip()
    energi = row.get("energi", 0)
    protein = row.get("protein", 0)
    lemak = row.get("lemak", 0)
    karbo = row.get("karbohidrat", 0)
    gambar = str(row.get("gambar", "")).strip()

    content = (
        f"Informasi gizi {nama}:\n"
        f"- Energi: {energi} kkal\n"
        f"- Protein: {protein} g\n"
        f"- Lemak: {lemak} g\n"
        f"- Karbohidrat: {karbo} g"
    )

    metadata = {
        "nutrition_id": f"nutrition_{row_index}",
        "name": nama,
        "source": "gizi_indo_450_cleaned.csv",
        "data_type": "nutrition",
        "chunk_type": "nutrition_profile",
        "energy_kcal": float(energi) if energi else 0,
        "protein_g": float(protein) if protein else 0,
        "fat_g": float(lemak) if lemak else 0,
        "carbs_g": float(karbo) if karbo else 0,
        "image_url": gambar,
    }

    return [{"content": content, "metadata": metadata}]


# ---------------------------------------------------------------------------
# INGREDIENT CHUNKING (Single chunk per food item)
# ---------------------------------------------------------------------------

def chunk_ingredient(item: dict, item_index: int) -> list[dict]:
    """
    Create a single chunk for one ingredient from indonesian_food.json.
    Fields: id, nama, deskripsi, gambar, harga
    """
    nama = str(item.get("nama", "")).strip()
    deskripsi = str(item.get("deskripsi", "")).strip()
    harga = item.get("harga", 0)
    gambar = str(item.get("gambar", "")).strip()

    content = (
        f"Bahan makanan: {nama}\n"
        f"Deskripsi: {deskripsi}\n"
        f"Harga estimasi: Rp {harga:,}"
    )

    metadata = {
        "ingredient_id": f"ingredient_{item_index}",
        "name": nama,
        "source": "indonesian_food.json",
        "data_type": "ingredient",
        "chunk_type": "ingredient_profile",
        "price_idr": int(harga) if harga else 0,
        "image_url": gambar,
    }

    return [{"content": content, "metadata": metadata}]
