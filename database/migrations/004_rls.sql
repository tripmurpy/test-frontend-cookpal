-- 04-rls.sql: Row Level Security for CookPal
-- Source: rag.md Section 8

-- Aktifkan RLS pd tabel user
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
