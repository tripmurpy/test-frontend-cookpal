-- 03-functions.sql: Search functions for RAG
-- Source: rag.md Section 3.4

-- 1. Semantic search murni
create or replace function match_recipes(
  query_embedding  vector(1024),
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

-- 2. Hybrid search (semantic + full-text) — DIREKOMENDASIKAN untuk produksi
-- Menggunakan RRF (Reciprocal Rank Fusion) logic sederhana
create or replace function hybrid_search_cookpal(
  query_text       text,
  query_embedding  vector(1024),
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
