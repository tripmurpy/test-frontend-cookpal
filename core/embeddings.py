"""
Embedding module using Hugging Face InferenceClient.
Model: BAAI/bge-m3 (1024 dimensions)
Uses HF Inference API - requires token with 'Inference Providers' permission.
"""
import os
import time
import numpy as np
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "BAAI/bge-m3")
EMBEDDING_DIMENSIONS = int(os.getenv("EMBEDDING_DIMENSIONS", "1024"))

MAX_RETRIES = 5
RETRY_DELAY = 10

_client: InferenceClient | None = None


def _get_client() -> InferenceClient:
    """Return a singleton InferenceClient."""
    global _client
    if _client is None:
        if not HF_TOKEN:
            raise ValueError("HF_TOKEN must be set in .env")
        _client = InferenceClient(token=HF_TOKEN)
    return _client


def get_embedding(text: str) -> list[float]:
    """
    Get embedding vector for a single text using HF InferenceClient.
    Returns a list of floats (1024-d vector).
    """
    client = _get_client()

    for attempt in range(MAX_RETRIES):
        try:
            result = client.feature_extraction(
                text=text,
                model=EMBEDDING_MODEL,
            )

            arr = np.array(result, dtype=np.float32)

            # Handle different response shapes
            if arr.ndim == 2:
                # (num_tokens, dim) → mean-pool
                embedding = arr.mean(axis=0).tolist()
            elif arr.ndim == 1:
                embedding = arr.tolist()
            else:
                # 3D: (1, num_tokens, dim)
                arr = arr.squeeze(0)
                embedding = arr.mean(axis=0).tolist() if arr.ndim == 2 else arr.tolist()

            return embedding[:EMBEDDING_DIMENSIONS]

        except Exception as e:
            error_str = str(e)
            if "503" in error_str or "loading" in error_str.lower():
                print(f"  ⏳ Model loading... retry {attempt + 1}/{MAX_RETRIES}")
                time.sleep(RETRY_DELAY)
            elif "429" in error_str or "rate" in error_str.lower():
                print(f"  ⚠️ Rate limited. Waiting {RETRY_DELAY}s...")
                time.sleep(RETRY_DELAY)
            elif attempt < MAX_RETRIES - 1:
                print(f"  ⚠️ Error: {e}. Retrying {attempt + 1}/{MAX_RETRIES}...")
                time.sleep(5)
            else:
                raise RuntimeError(f"Failed after {MAX_RETRIES} retries: {e}")

    raise RuntimeError(f"Failed after {MAX_RETRIES} retries")


def get_embeddings_batch(texts: list[str], batch_size: int = 8) -> list[list[float]]:
    """
    Get embeddings for multiple texts.
    Processes one-by-one via API with rate limiting.
    """
    all_embeddings = []
    for i, text in enumerate(texts):
        embedding = get_embedding(text)
        all_embeddings.append(embedding)
        # Rate limiting: small delay every 10 requests
        if (i + 1) % 10 == 0:
            time.sleep(1)
    return all_embeddings
