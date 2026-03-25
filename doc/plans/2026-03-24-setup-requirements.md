# Project Requirements & Configuration (CookPal AI)

**Date:** 2026-03-24
**Topic:** Critical setup items for project execution

## 1. External Services & API Keys
Berikut adalah daftar akun dan kunci API yang diperlukan untuk menjalankan sistem CookPal AI secara penuh:

| Layanan | Fungsi | Tipe Kunci |
| :--- | :--- | :--- |
| **Supabase** | DB, Auth, Vector | `SUPABASE_URL`, `ANON_KEY`, `SERVICE_ROLE_KEY` |
| **LLM Provider** | Otak AI (Resep/Chat) | `GROQ_API_KEY` atau `OPENAI_API_KEY` |
| **Embedding** | Pencarian RAG | `EMBEDDING_MODEL_KEY` (Bisa sama dengan LLM) |
| **Storage** | Simpan gambar resep | (Opsional) Supabase Bucket |

## 2. Environment Variables (`.env`)
Buat file bernama `.env` di root folder dengan format berikut:

```bash
# --- DATABASE (SUPABASE) ---
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key

# --- AI MODEL CONFIG ---
# Pilih salah satu (default: Groq untuk kecepatan)
LLM_PROVIDER=groq
GROQ_API_KEY=gsk_xxx...
# OPENAI_API_KEY=sk-xxx...

# --- RAG & EMBEDDING ---
EMBEDDING_MODEL=text-embedding-3-small
EMBEDDING_API_KEY=sk-xxx...

# --- BACKEND SETTINGS ---
FASTAPI_PORT=8000
CORS_ORIGINS=["http://localhost:3000", "http://localhost:5173"]
```

## 3. Infrastruktur & Software
*   **Python 3.10+**: Runtime utama backend.
*   **PostgreSQL with pgvector**: Sudah tersedia otomatis di Supabase.
*   **Node.js (Opsional)**: Jika ingin menjalankan frontend secara lokal.
*   **Git**: Untuk manajemen versi.

## 4. Keamanan (Security Matrix)
*   **Row Level Security (RLS)**: Diaktifkan pada tabel `user_recipes` dan `chat_history`.
*   **JWT Validation**: Digunakan oleh FastAPI untuk mengecek identitas pengirim request.
*   **Rate Limiting**: Maksimal 10 request resep per menit per user (untuk mengontrol biaya API).

## 5. Dataset Awal (Knowledge Base)
Simpan file resep dalam format `.md` atau `.json` di folder berikut agar RAG bisa mempelajarinya:
*   `data/recipes/`: Kumpulan database resep.
*   `data/nutrition/`: Info gizi bahan makanan.
