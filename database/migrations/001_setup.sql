-- 01-setup.sql: Setup extensions, tables and indexes for RAG
-- Source: rag.md Section 3.1 & 3.2

-- 3.1 Aktifkan pgvector
create extension if not exists vector;

-- 3.2 Tabel Utama RAG: documents
create table if not exists documents (
  id           bigserial primary key,
  content      text not null,                          -- teks chunk yang di-embed
  metadata     jsonb default '{}'::jsonb,              -- info tambahan (lihat seksi metadata)
  embedding    vector(1024),                           -- BAAI/bge-m3 (dimensions: 1024)
  fts          tsvector generated always as (
                 to_tsvector('indonesian', content)
               ) stored,                              -- full-text search bahasa Indonesia
  created_at   timestamptz default now(),
  updated_at   timestamptz default now()
);

-- Index untuk vector similarity search (IVFFlat)
-- Note: 'lists' depends on data size. For ~1k-10k rows, 100 is a good start.
create index if not exists documents_embedding_idx
  on documents using ivfflat (embedding vector_cosine_ops)
  with (lists = 100);

-- Index untuk full-text search
create index if not exists documents_fts_idx
  on documents using gin(fts);

-- Index untuk filter metadata (GIN on jsonb)
create index if not exists documents_metadata_idx
  on documents using gin(metadata);
