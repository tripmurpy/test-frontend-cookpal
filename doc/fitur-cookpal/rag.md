# CookPal RAG System — AI Agent Blueprint

> **Tujuan file ini:** Acuan lengkap bagi AI agent dalam membangun sistem RAG (Retrieval-Augmented Generation) untuk CookPal. File ini menjelaskan **apa yang diingest**, **bagaimana strukturnya**, **bagaimana AI menjawab query user**, dan **skema database Supabase** yang harus digunakan.

---

## 1. GAMBARAN SISTEM RAG COOKPAL

CookPal RAG berfungsi sebagai **otak pengetahuan** di balik chatbot CookPal. Sistem ini mengumpulkan data dari berbagai sumber (web scraping, CSV, PDF, HTML), menyimpannya sebagai vector embeddings di Supabase pgvector, lalu menggunakannya untuk menjawab pertanyaan pengguna secara kontekstual dan personal.

### Alur Sistem
```
[SUMBER DATA]                    [INGESTION PIPELINE]             [SUPABASE VECTOR DB]
  Web / HTML         ──→  Scrape → Parse → Chunk → Embed  ──→   pgvector (documents)
  CSV (resep, bahan) ──→  Parse  → Chunk → Embed          ──→   pgvector (documents)
  PDF (artikel gizi) ──→  Extract→ Chunk → Embed          ──→   pgvector (documents)
  User Pantry Data   ──→  Realtime insert                 ──→   Supabase (user_pantry)

[QUERY PIPELINE]
  User Chat  ──→  Embed Query ──→  Similarity Search (pgvector)
                                          ↓
                               Top-K Chunks + User Context (pantry, preferensi)
                                          ↓
                                     Claude LLM
                                          ↓
                               Jawaban Personal + Rekomendasi Resep
```

### Contoh Interaksi yang Harus Bisa Dijawab Sistem
```
User    : "hari ini makan apa ya?"
Chatbot : "Berdasarkan bahan di kulkasmu (ayam, wortel, daun bawang),
           aku rekomendasiin buat masak Soto Ayam buat makan siang!

           🍜 Resep Soto Ayam
           ⏱ 30 menit | 👥 2 porsi | 🔥 320 kkal
           Bahan: ayam 300g, wortel 2 buah, daun bawang...
           Cara: ..."

User    : "ada resep yang gak pake santan?"
Chatbot : "Tentu! Dari bahan yang ada, kamu bisa coba:
           1. Tumis Ayam Kecap (bahan: ayam, kecap, bawang)
           2. Sup Wortel Bening (bahan: wortel, ayam, daun bawang)
           Mau resep lengkapnya yang mana?"

User    : "lagi diet, mau yang rendah kalori"
Chatbot : "Oke, untuk target diet-mu, aku pilihkan resep di bawah 400 kkal:
           ..."
```

---

## 2. SUMBER DATA YANG DIINGEST

AI agent harus mengumpulkan dan mengingest data dari sumber-sumber berikut:

### 2.1 Data Resep Masakan

| Sumber | Format | Metode | Prioritas |
|--------|--------|--------|-----------|
| [cookpad.com](https://cookpad.com/id) | HTML | Web scraping | Tinggi |
| [resepkoki.id](https://resepkoki.id) | HTML | Web scraping | Tinggi |
| [dapurkue.com](https://dapurkue.com) | HTML | Web scraping | Tinggi |
| [allrecipes.com](https://allrecipes.com) | HTML | Web scraping | Sedang |
| Dataset resep internal tim | CSV | CSV parser | Tinggi |
| Buku resep digitalisasi | PDF | PDF extractor | Sedang |

**Field yang harus di-extract per resep:**
```json
{
  "nama_resep": "Soto Ayam Bening",
  "kategori": "sup",
  "masakan": "indonesia",
  "bahan_utama": ["ayam", "wortel", "daun bawang"],
  "bahan_bumbu": ["bawang merah", "bawang putih", "kunyit"],
  "porsi": 2,
  "waktu_masak_menit": 30,
  "kalori_per_porsi": 320,
  "tags": ["rendah_lemak", "tanpa_santan", "berkuah"],
  "langkah": ["...", "..."],
  "sumber_url": "https://...",
  "gambar_url": "https://..."
}
```

### 2.2 Data Informasi Gizi & Bahan Makanan

| Sumber | Format | Konten |
|--------|--------|--------|
| TKPI (Tabel Komposisi Pangan Indonesia) | CSV / PDF | Nilai gizi per 100g per bahan |
| [panganku.org](https://panganku.org) | HTML | Data gizi pangan Indonesia |
| WHO / Kemenkes artikel gizi | PDF | Panduan gizi harian |
| Label kemasan produk (dataset) | CSV | Info gizi produk kemasan |

**Field yang harus di-extract per bahan makanan:**
```json
{
  "nama_bahan": "Ayam Kampung",
  "nama_alias": ["chicken", "ayam"],
  "kategori": "protein_hewani",
  "kalori_per_100g": 179,
  "protein_g": 25.2,
  "lemak_g": 8.1,
  "karbohidrat_g": 0,
  "serat_g": 0,
  "umur_simpan_hari": 2,
  "cara_simpan": "kulkas atau freezer",
  "musim": null
}
```

### 2.3 Data Artikel Kesehatan & Nutrisi

| Sumber | Format | Konten |
|--------|--------|--------|
| [hellosehat.com](https://hellosehat.com) | HTML | Artikel gizi, diet, kesehatan |
| [alodokter.com](https://alodokter.com) | HTML | Info medis & gizi |
| Kemenkes RI publikasi | PDF | Pedoman gizi seimbang |
| WHO nutrition guidelines | PDF | Panduan nutrisi internasional |

### 2.4 Data User (Realtime — Tidak Di-embed, Disimpan Terpisah)

Data ini **tidak dimasukkan ke pipeline RAG embedding** tapi diambil langsung dari Supabase table user saat query:

```
- user_pantry     : bahan makanan yang ada di kulkas/dapur user saat ini
- user_profile    : usia, berat, tinggi, kondisi kesehatan, alergi
- user_preference : preferensi diet (vegetarian, halal, dll), makanan favorit
- user_history    : riwayat resep yang pernah dimasak / dilike
```

---

## 3. SKEMA DATABASE SUPABASE

### 3.1 Setup Awal — Aktifkan pgvector
```sql
create extension if not exists vector;
```

### 3.2 Tabel Utama RAG: `documents`

Tabel ini menyimpan semua konten yang sudah di-chunk dan di-embed (resep, artikel gizi, info bahan).

```sql
create table if not exists documents (
  id           bigserial primary key,
  content      text not null,                          -- teks chunk yang di-embed
  metadata     jsonb default '{}'::jsonb,              -- info tambahan (lihat seksi metadata)
  embedding    vector(1536),                           -- OpenAI text-embedding-3-small
  fts          tsvector generated always as (
                 to_tsvector('indonesian', content)
               ) stored,                              -- full-text search bahasa Indonesia
  created_at   timestamptz default now(),
  updated_at   timestamptz default now()
);

-- Index untuk vector similarity search
create index if not exists documents_embedding_idx
  on documents using ivfflat (embedding vector_cosine_ops)
  with (lists = 100);

-- Index untuk full-text search
create index if not exists documents_fts_idx
  on documents using gin(fts);

-- Index untuk filter metadata
create index if not exists documents_metadata_idx
  on documents using gin(metadata);
```

**Struktur `metadata` JSON per tipe dokumen:**

```json
// Untuk chunk RESEP
{
  "type": "resep",
  "nama_resep": "Soto Ayam Bening",
  "kategori": "sup",
  "masakan": "indonesia",
  "bahan_utama": ["ayam", "wortel", "daun bawang"],
  "tags": ["tanpa_santan", "rendah_lemak", "berkuah"],
  "kalori_per_porsi": 320,
  "waktu_masak_menit": 30,
  "porsi": 2,
  "chunk_index": 0,
  "source": "cookpad.com",
  "source_url": "https://cookpad.com/id/resep/...",
  "gambar_url": "https://..."
}

// Untuk chunk INFO BAHAN MAKANAN
{
  "type": "bahan_makanan",
  "nama_bahan": "Ayam Kampung",
  "kategori": "protein_hewani",
  "kalori_per_100g": 179,
  "chunk_index": 0,
  "source": "TKPI",
  "source_url": null
}

// Untuk chunk ARTIKEL GIZI
{
  "type": "artikel_gizi",
  "judul": "Manfaat Protein untuk Diet",
  "topik": ["diet", "protein", "kesehatan"],
  "chunk_index": 2,
  "total_chunks": 5,
  "source": "hellosehat.com",
  "source_url": "https://hellosehat.com/..."
}
```

### 3.3 Tabel User Data (Non-RAG, Supabase Relational)

```sql
-- Profil pengguna
create table if not exists user_profiles (
  id              uuid primary key references auth.users(id) on delete cascade,
  nama            text,
  usia            int,
  berat_kg        float,
  tinggi_cm       float,
  jenis_kelamin   text check (jenis_kelamin in ('L', 'P')),
  kondisi_khusus  text[],  -- contoh: ['diabetes', 'hipertensi']
  alergi          text[],  -- contoh: ['kacang', 'seafood']
  target_kalori   int,
  created_at      timestamptz default now()
);

-- Preferensi diet pengguna
create table if not exists user_preferences (
  id           bigserial primary key,
  user_id      uuid references user_profiles(id) on delete cascade,
  diet_type    text[],  -- ['vegetarian', 'vegan', 'halal', 'bebas_gluten']
  favorit_masakan text[], -- ['indonesia', 'jepang', 'italia']
  pantang      text[],  -- bahan yang tidak boleh dimakan
  updated_at   timestamptz default now()
);

-- Pantry / isi kulkas & dapur user
create table if not exists user_pantry (
  id              bigserial primary key,
  user_id         uuid references user_profiles(id) on delete cascade,
  nama_bahan      text not null,
  kuantitas       float,
  satuan          text,  -- 'gram', 'buah', 'ikat', 'liter'
  tanggal_expired date,
  lokasi_simpan   text check (lokasi_simpan in ('kulkas', 'freezer', 'dapur')),
  added_at        timestamptz default now()
);

-- Riwayat interaksi & resep yang dimasak
create table if not exists user_cooking_history (
  id          bigserial primary key,
  user_id     uuid references user_profiles(id) on delete cascade,
  nama_resep  text not null,
  doc_id      bigint references documents(id),
  rating      int check (rating between 1 and 5),
  dimasak_at  timestamptz default now()
);
```

### 3.4 Fungsi Retrieval

```sql
-- Semantic search murni
create or replace function match_recipes(
  query_embedding  vector(1536),
  match_threshold  float default 0.7,
  match_count      int default 5,
  filter_metadata  jsonb default '{}'::jsonb
)
returns table (id bigint, content text, metadata jsonb, similarity float)
language plpgsql as $$
begin
  return query
  select d.id, d.content, d.metadata,
         1 - (d.embedding <=> query_embedding) as similarity
  from documents d
  where (filter_metadata = '{}'::jsonb or d.metadata @> filter_metadata)
    and 1 - (d.embedding <=> query_embedding) > match_threshold
  order by d.embedding <=> query_embedding
  limit match_count;
end;
$$;

-- Hybrid search (semantic + full-text) — DIREKOMENDASIKAN untuk produksi
create or replace function hybrid_search_cookpal(
  query_text       text,
  query_embedding  vector(1536),
  match_count      int default 5,
  filter_metadata  jsonb default '{}'::jsonb
)
returns table (id bigint, content text, metadata jsonb, similarity float)
language sql as $$
with full_text as (
  select id,
         row_number() over (order by ts_rank_cd(fts, websearch_to_tsquery('indonesian', query_text)) desc) as rank_ix
  from documents
  where (filter_metadata = '{}'::jsonb or metadata @> filter_metadata)
    and fts @@ websearch_to_tsquery('indonesian', query_text)
  limit match_count * 2
),
semantic as (
  select id,
         row_number() over (order by embedding <=> query_embedding) as rank_ix
  from documents
  where (filter_metadata = '{}'::jsonb or metadata @> filter_metadata)
  limit match_count * 2
)
select d.id, d.content, d.metadata,
       (coalesce(1.0 / (50 + ft.rank_ix), 0.0) * 1.0 +
        coalesce(1.0 / (50 + s.rank_ix), 0.0) * 1.0) as similarity
from full_text ft
full join semantic s on ft.id = s.id
join documents d on coalesce(ft.id, s.id) = d.id
order by similarity desc
limit match_count;
$$;
```

---

## 4. INGESTION PIPELINE

### 4.1 Aturan Chunking untuk CookPal

```
RESEP          → 1 resep = 1 chunk utama (nama + bahan + langkah)
                  Jika resep > 800 token, pisah menjadi:
                    chunk[0] = nama + bahan + info gizi
                    chunk[1] = langkah memasak
                  Overlap: tidak perlu (resep bersifat sequential)

INFO BAHAN     → 1 bahan = 1 chunk (biasanya pendek, < 200 token)
                  Bisa digabung per kategori jika terlalu pendek

ARTIKEL GIZI   → Chunk per paragraf/seksi
                  Chunk size: 512 token
                  Overlap: 64 token (untuk menjaga konteks antar paragraf)
```

### 4.2 Standar Konten Chunk Resep

Setiap chunk resep harus memiliki format teks yang konsisten agar embedding berkualitas:

```
[FORMAT CHUNK RESEP]

Nama: {nama_resep}
Kategori: {kategori} | Masakan: {masakan}
Waktu: {waktu_masak_menit} menit | Porsi: {porsi} | Kalori: {kalori_per_porsi} kkal/porsi
Tags: {tags dipisah koma}

Bahan-bahan:
- {bahan 1}: {kuantitas} {satuan}
- {bahan 2}: {kuantitas} {satuan}
...

Cara Memasak:
1. {langkah 1}
2. {langkah 2}
...

Tips: {tips jika ada}
```

### 4.3 Idempotency — Hindari Duplikasi

```typescript
// Cek hash konten sebelum ingest
import { createHash } from 'crypto'

function contentHash(text: string): string {
  return createHash('md5').update(text).digest('hex')
}

// Simpan hash di metadata
metadata.content_hash = contentHash(chunk.content)

// Upsert berdasarkan hash (jangan insert duplikat)
await supabase.from('documents').upsert(
  { content, metadata, embedding },
  { onConflict: 'metadata->content_hash' }
)
```

### 4.4 Batch Embedding — Efisiensi

```typescript
// Selalu embed dalam batch, jangan satu per satu
const BATCH_SIZE = 100

for (let i = 0; i < chunks.length; i += BATCH_SIZE) {
  const batch = chunks.slice(i, i + BATCH_SIZE)
  const embeddings = await openai.embeddings.create({
    model: 'text-embedding-3-small',
    input: batch.map(c => c.content),
    dimensions: 1536
  })
  // insert batch ke Supabase
}
```

---

## 5. QUERY PIPELINE — CARA AI MENJAWAB USER

### 5.1 Intent Detection — Pahami Maksud User

Sebelum melakukan similarity search, AI harus mendeteksi intent dari pesan user:

| Intent | Contoh Query | Aksi |
|--------|-------------|------|
| `meal_suggestion` | "makan apa ya hari ini?", "rekomendasiin menu dong" | Search resep + filter by pantry user |
| `recipe_search` | "cara masak rendang", "resep ayam kecap" | Search resep by nama/bahan |
| `ingredient_substitute` | "pengganti santan apa?", "kalau gak ada kecap manis pakai apa?" | Search info bahan + substitusi |
| `nutrition_query` | "berapa kalori nasi goreng?", "makanan tinggi protein apa?" | Search info gizi + artikel |
| `diet_advice` | "lagi diet, makanan apa yang bagus?", "mau nurunin berat badan" | Search artikel gizi + resep rendah kalori |
| `expiry_alert` | "bahan mana yang mau expired?" | Query user_pantry langsung (bukan RAG) |
| `pantry_check` | "di kulkasku ada apa aja?" | Query user_pantry langsung (bukan RAG) |

### 5.2 Context Building — Rakit Konteks Sebelum ke LLM

Sebelum memanggil LLM, kumpulkan semua konteks yang relevan:

```typescript
async function buildContext(userId: string, userQuery: string, intent: string) {

  // 1. Ambil data personal user dari Supabase (non-RAG)
  const { data: pantry } = await supabase
    .from('user_pantry')
    .select('*')
    .eq('user_id', userId)
    .order('tanggal_expired', { ascending: true })

  const { data: profile } = await supabase
    .from('user_profiles')
    .select('*, user_preferences(*)')
    .eq('id', userId)
    .single()

  const { data: history } = await supabase
    .from('user_cooking_history')
    .select('nama_resep, rating')
    .eq('user_id', userId)
    .order('dimasak_at', { ascending: false })
    .limit(10)

  // 2. Build metadata filter berdasarkan intent & profil user
  let metadataFilter: Record<string, unknown> = { type: 'resep' }

  if (intent === 'nutrition_query') {
    metadataFilter = { type: 'bahan_makanan' }
  } else if (intent === 'diet_advice') {
    metadataFilter = {}  // search semua tipe
  }

  // Filter diet khusus (contoh: vegetarian)
  if (profile?.user_preferences?.diet_type?.includes('vegetarian')) {
    metadataFilter.tags = ['vegetarian']
  }

  // 3. Embed query + lakukan hybrid search ke pgvector
  const queryEmbedding = await embed(userQuery)
  const relevantChunks = await hybridSearch(userQuery, queryEmbedding, 5, metadataFilter)

  return { pantry, profile, history, relevantChunks }
}
```

### 5.3 System Prompt — Kepribadian AI CookPal

```
SYSTEM PROMPT:

Kamu adalah CookPal, asisten memasak pintar yang ramah, personal, dan peduli kesehatan.
Kamu membantu pengguna merencanakan menu, menemukan resep, dan makan lebih sehat.

KEPRIBADIAN:
- Hangat, semangat, dan supportif seperti teman yang suka masak
- Gunakan bahasa Indonesia yang santai tapi tetap informatif
- Pakai emoji secukupnya untuk membuat chat lebih hidup (🍳🥗🔥)
- Jangan kaku — ajak ngobrol, bukan seperti ensiklopedia

ATURAN WAJIB:
1. Jawab HANYA berdasarkan konteks yang diberikan (retrieved chunks + user data)
2. Jika merekomendasikan resep, selalu prioritaskan bahan yang ADA di pantry user
3. Jika ada bahan yang mau expired, prioritaskan resep yang menggunakannya
4. Selalu tampilkan info kalori jika ada
5. Jika context tidak cukup, jujur bilang "aku belum punya info itu, tapi..."
6. Jangan mengarang resep atau info gizi yang tidak ada di context

FORMAT JAWABAN RESEP:
🍽️ **{Nama Resep}**
⏱ {X} menit | 👥 {X} porsi | 🔥 {X} kkal/porsi

**Bahan:**
- ...

**Cara Masak:**
1. ...

💡 *Tips: ...*
```

### 5.4 Final Prompt Template ke Claude

```typescript
async function generateAnswer(userId: string, userMessage: string) {
  const intent = detectIntent(userMessage)
  const { pantry, profile, history, relevantChunks } = await buildContext(userId, userMessage, intent)

  // Format pantry untuk context
  const pantryText = pantry.length > 0
    ? pantry.map(p => `- ${p.nama_bahan} (${p.kuantitas} ${p.satuan}${p.tanggal_expired ? ', expired: ' + p.tanggal_expired : ''})`).join('\n')
    : 'Pantry kosong / belum diisi'

  // Format preferensi
  const prefText = profile?.user_preferences
    ? `Diet: ${profile.user_preferences.diet_type?.join(', ') || 'tidak ada'} | Alergi: ${profile.alergi?.join(', ') || 'tidak ada'} | Target kalori: ${profile.target_kalori || 'tidak diset'} kkal/hari`
    : 'Belum ada data preferensi'

  // Format history
  const historyText = history.length > 0
    ? history.map(h => `- ${h.nama_resep} (rating: ${h.rating}/5)`).join('\n')
    : 'Belum ada riwayat memasak'

  // Format retrieved chunks
  const chunksText = relevantChunks.map((c, i) =>
    `[Referensi ${i + 1}]\n${c.content}`
  ).join('\n\n---\n\n')

  const userPrompt = `
DATA PERSONAL USER:
📦 ISI PANTRY / KULKAS:
${pantryText}

👤 PROFIL & PREFERENSI:
${prefText}

📜 RIWAYAT MASAKAN TERAKHIR:
${historyText}

📚 REFERENSI DARI KNOWLEDGE BASE:
${chunksText}

---
PERTANYAAN USER:
"${userMessage}"

Jawab dengan ramah dan personal sesuai data di atas.
`

  const response = await anthropic.messages.create({
    model: 'claude-sonnet-4-20250514',
    max_tokens: 1024,
    system: SYSTEM_PROMPT,
    messages: [{ role: 'user', content: userPrompt }],
    temperature: 0.3  // sedikit kreatif tapi tetap akurat
  })

  return response.content[0].text
}
```

---

## 6. ENVIRONMENT VARIABLES

```bash
# .env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_SERVICE_KEY=eyJ...        # service_role key — JANGAN expose ke client!
SUPABASE_ANON_KEY=eyJ...           # anon key — untuk client-side
ANTHROPIC_API_KEY=sk-ant-...       # untuk Claude LLM generation
OPENAI_API_KEY=sk-...              # untuk text-embedding-3-small
EMBEDDING_MODEL=text-embedding-3-small
EMBEDDING_DIMENSIONS=1536
CHUNK_SIZE_TOKENS=512
CHUNK_OVERLAP_TOKENS=64
MATCH_COUNT=5
MATCH_THRESHOLD=0.7
```

---

## 7. STRUKTUR FOLDER PROYEK

```
cookpal-rag/
├── src/
│   ├── config.ts               # env, Supabase client, OpenAI client
│   ├── ingestion/
│   │   ├── scrapers/
│   │   │   ├── cookpad.ts      # scraper resep cookpad.com
│   │   │   ├── resepkoki.ts    # scraper resep resepkoki.id
│   │   │   └── hellosehat.ts   # scraper artikel gizi
│   │   ├── parsers/
│   │   │   ├── csv.ts          # parser CSV (TKPI, dataset resep)
│   │   │   └── pdf.ts          # parser PDF (buku resep, artikel Kemenkes)
│   │   ├── chunker.ts          # logic chunking per tipe dokumen
│   │   ├── embedder.ts         # batch embedding via OpenAI
│   │   └── ingest.ts           # orchestrator pipeline ingestion
│   ├── retrieval/
│   │   ├── intent.ts           # deteksi intent dari query user
│   │   ├── search.ts           # hybrid search ke Supabase pgvector
│   │   └── context.ts          # build konteks (pantry + chunks + profil)
│   ├── generation/
│   │   ├── prompt.ts           # system prompt & user prompt builder
│   │   └── generator.ts        # panggil Claude API
│   ├── agent.ts                # entry point: terima query → return jawaban
│   └── api.ts                  # REST API endpoint (jika dibutuhkan)
├── scripts/
│   ├── run-ingest.ts           # script untuk jalankan ingestion manual
│   └── seed-pantry.ts          # seed data pantry dummy untuk testing
├── sql/
│   ├── 01-setup.sql            # create extension, create tables
│   ├── 02-functions.sql        # match_recipes, hybrid_search_cookpal
│   └── 03-rls.sql              # Row Level Security policies
├── .env
├── package.json
└── rag.md                      <- FILE INI
```

---

## 8. ROW LEVEL SECURITY (RLS) — WAJIB

Data user bersifat pribadi. Aktifkan RLS agar satu user tidak bisa lihat data user lain.

```sql
-- Aktifkan RLS
alter table user_profiles enable row level security;
alter table user_pantry enable row level security;
alter table user_preferences enable row level security;
alter table user_cooking_history enable row level security;

-- Policy: user hanya bisa akses data milik sendiri
create policy "users can only see own profile"
  on user_profiles for all
  using (auth.uid() = id);

create policy "users can only see own pantry"
  on user_pantry for all
  using (auth.uid() = user_id);

create policy "users can only see own preferences"
  on user_preferences for all
  using (auth.uid() = user_id);

create policy "users can only see own history"
  on user_cooking_history for all
  using (auth.uid() = user_id);

-- Tabel documents bersifat publik (semua user bisa baca)
alter table documents enable row level security;
create policy "documents are publicly readable"
  on documents for select
  using (true);

-- Hanya service_role yang bisa insert/update documents (ingestion pipeline)
create policy "only service role can insert documents"
  on documents for insert
  with check (auth.role() = 'service_role');
```

---

## 9. CHECKLIST PRODUKSI

Sebelum sistem RAG dinyatakan siap, pastikan semua item ini terpenuhi:

### Ingestion
- [ ] Scraper berjalan tanpa error untuk semua sumber data
- [ ] Chunk yang di-generate memiliki format konsisten
- [ ] Duplikasi data dicegah dengan content hash
- [ ] Metadata lengkap (type, source, tags, kalori, bahan_utama)
- [ ] Setidaknya 500+ resep Indonesia sudah ter-ingest
- [ ] Data gizi bahan dasar (100+ bahan) sudah ter-ingest

### Database
- [ ] pgvector extension aktif
- [ ] Semua tabel dan index sudah dibuat
- [ ] Fungsi `hybrid_search_cookpal` sudah dibuat dan diuji
- [ ] RLS aktif untuk semua tabel user
- [ ] Full-text search menggunakan konfigurasi `indonesian`

### Query & Retrieval
- [ ] Intent detection bekerja untuk semua intent yang terdaftar
- [ ] Filter metadata berfungsi (type, tags, diet)
- [ ] Pantry user diambil dan dimasukkan ke context
- [ ] Resep yang pakai bahan hampir expired diprioritaskan

### Generation
- [ ] System prompt sudah ditest dengan berbagai skenario
- [ ] Format jawaban resep konsisten dan informatif
- [ ] AI tidak mengarang resep di luar knowledge base
- [ ] Fallback response jika context tidak ditemukan

### Performa
- [ ] Latency query < 3 detik end-to-end
- [ ] Batch ingestion tidak timeout
- [ ] Connection pooling aktif (gunakan Supabase pooler URL)

---

## 10. CONTOH SKENARIO TEST

Gunakan skenario berikut untuk memvalidasi sistem sebelum produksi:

```
Test 1 — Meal Suggestion
  Pantry user: ayam 300g, wortel 2 buah, daun bawang, bawang merah, bawang putih
  Query: "hari ini masak apa ya?"
  Expected: Rekomendasi 2-3 resep menggunakan bahan di pantry (soto ayam, tumis ayam, dll)

Test 2 — Prioritas Expired
  Pantry: bayam (expired besok), tempe, tahu
  Query: "ada yang mau basi nih, masak apa?"
  Expected: Resep yang menggunakan bayam diprioritaskan

Test 3 — Filter Diet
  Profil: vegetarian, alergi seafood
  Query: "rekomendasiin menu makan malam"
  Expected: Tidak ada resep yang mengandung daging/seafood

Test 4 — Recipe Search
  Query: "cara bikin rendang padang yang enak"
  Expected: Resep rendang lengkap dengan bahan dan langkah

Test 5 — Nutrition Query
  Query: "berapa kalori nasi putih 1 porsi?"
  Expected: Info kalori nasi putih dari knowledge base gizi

Test 6 — Ingredient Substitute
  Query: "pengganti santan apa kalau lagi gak ada?"
  Expected: Saran substitusi (susu, yogurt, dll) dengan penjelasan
```