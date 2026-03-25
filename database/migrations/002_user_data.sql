-- 02-user-data.sql: User tables and profiles
-- Source: rag.md Section 3.3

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
